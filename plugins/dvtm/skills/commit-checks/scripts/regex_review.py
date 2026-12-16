"""Review staged or cumulative Python regex calls against a protected target."""

import ast
from collections import Counter
from functools import cache
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import tokenize
from typing import NamedTuple


POLICY = ".devtools/regex-review.json"
FLAGS_SLOT = {"compile": 2, "match": 3, "fullmatch": 3, "search": 3, "findall": 3,
              "finditer": 3, "split": 4, "sub": 5, "subn": 5}


class Pending(NamedTuple):
    repo: Path
    objects: str


def git(repo, *args, optional=False):
    env = None
    if isinstance(repo, Pending):
        env = dict(os.environ, GIT_OBJECT_DIRECTORY=repo.objects,
                   GIT_AUTHOR_NAME="commit checks", GIT_AUTHOR_EMAIL="checks@invalid",
                   GIT_COMMITTER_NAME="commit checks", GIT_COMMITTER_EMAIL="checks@invalid")
        repo = repo.repo
    result = subprocess.run(["git", "-C", repo, *args], capture_output=True, env=env)
    if optional and result.returncode == 1:
        return None
    if result.returncode:
        raise ValueError(f"git {args[0]} failed: {os.fsdecode(result.stderr).strip()}")
    return result.stdout


def staged_compare(repo, prefix, *, target, head, tree, parents):
    """Keep the synthetic tip private, including for pending octopus merges."""
    objects = git(repo, "rev-parse", "--path-format=absolute", "--git-path", "objects")
    with tempfile.TemporaryDirectory(prefix="regex-review-") as directory:
        info = Path(directory) / "info"
        info.mkdir()
        (info / "alternates").write_bytes(objects)
        view = Pending(repo, directory)
        args = [arg for parent in (head, *parents) for arg in ("-p", parent)]
        tip = git(view, "commit-tree", tree, *args, "-m", "staged comparison").decode().strip()
        return compare(view, prefix, target=target, tip=tip, tree=tree)


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate JSON key")
    return fields


def locations(repo, prefix):
    key = hashlib.sha256(str(prefix).encode()).hexdigest()
    directory = Path("devtools/regex-review") / key
    paths = [git(repo, "rev-parse", "--path-format=absolute", option).removesuffix(b"\n")
             for option in ("--git-common-dir", "--git-dir")]
    common, local = (Path(os.fsdecode(path)).resolve(strict=True) for path in paths)
    return common, common / directory / "selection.json", local / directory / "binding.json"


def target_record(repo, common, prefix, ref):
    if not isinstance(ref, str) or not ref.startswith(("refs/heads/", "refs/remotes/")):
        raise ValueError("choose a fully qualified integration ref")
    git(repo, "check-ref-format", ref)
    if (git(repo, "symbolic-ref", "-q", ref, optional=True) is not None
            or git(repo, "symbolic-ref", "-q", "HEAD", optional=True) == os.fsencode(ref) + b"\n"):
        raise ValueError("choose a direct ref other than the current branch")
    commit = git(repo, "show-ref", "--verify", "--hash", ref).decode().strip()
    if git(repo, "cat-file", "-t", commit) != b"commit\n":
        raise ValueError(f"{ref} must name a commit")
    return dict(version=1, repository=str(common), prefix=str(prefix), ref=ref, commit=commit)


def read_record(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing or invalid {path.name}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    except ValueError as exc:
        raise ValueError(f"invalid {path.name}: {exc}") from exc
    if not isinstance(value, dict) or type(value.get("version")) is not int:
        raise ValueError(f"invalid {path.name}")
    return value


def present(path):
    try:
        path.lstat()
    except FileNotFoundError:
        return False
    return True


def bind_target(repo, prefix, *, ref):
    common, selection, binding = locations(repo, prefix)
    record = target_record(repo, common, prefix, ref)
    if present(selection) and read_record(selection).get("ref") != ref:
        raise ValueError("remove the existing enrollment before changing the selected ref")
    for path in (selection, binding):
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as scratch:
            staged = Path(scratch) / path.name
            staged.write_text(json.dumps(record) + "\n", encoding="utf-8")
            staged.replace(path)
    print(f"Bound regex review to {ref} at {record['commit']}")


def resolve_target(repo, prefix, *, head, tree):
    common, selection, binding = locations(repo, prefix)
    if not any(present(path) for path in (selection, binding)):
        name = (prefix / POLICY).as_posix()
        if any(rev and git(repo, "--literal-pathspecs", "ls-tree", "-z", rev, "--", name)
               for rev in (head, tree)):
            raise ValueError(f"{POLICY} needs a trusted target")
        return None
    selected = read_record(selection)
    current = target_record(repo, common, prefix, selected.get("ref"))
    if selected != current or read_record(binding) != current:
        raise ValueError("stale or mismatched regex target binding")
    return current["commit"]


def read_policy(data: bytes) -> dict:
    policy = json.loads(data.decode("utf-8"), object_pairs_hook=unique_fields)
    if (not isinstance(policy, dict) or set(policy) != {"version", "roots", "inventory", "decisions"}
            or type(policy["version"]) is not int or policy["version"] != 1):
        raise ValueError(f"{POLICY} needs a version 1 policy")
    for field in ("roots", "inventory"):
        paths = policy[field]
        if not isinstance(paths, list) or not paths:
            raise ValueError(f"{POLICY} needs {field}")
        for name in paths:
            if field == "roots" and name == ".":
                continue
            if (not isinstance(name, str) or not name.strip() or "\\" in name or "\0" in name
                    or any(part in {"", ".", ".."} for part in name.split("/"))):
                raise ValueError(f"invalid path in {POLICY} {field}")
        if len(set(paths)) != len(paths):
            raise ValueError(f"duplicate path in {POLICY} {field}")
    if not isinstance(policy["decisions"], list):
        raise ValueError("decisions must be a list")
    seen = set()
    for row in policy["decisions"]:
        validate_decision(row, policy["roots"])
        key = identity(row)
        if key in seen:
            raise ValueError("duplicate decision")
        seen.add(key)
    return policy


def validate_decision(row, roots):
    fields = {"path", "symbol", "operation", "pattern", "flags", "max_count", "owner", "rationale", "review"}
    if not isinstance(row, dict) or set(row) != fields:
        raise ValueError("invalid decision fields")
    for name in fields - {"pattern", "flags", "max_count"}:
        if not isinstance(row[name], str) or not row[name].strip():
            raise ValueError(f"invalid decision {name}")
    path = row["path"]
    if (not path.endswith(".py") or "\\" in path or "\0" in path
            or any(part in {"", ".", ".."} for part in path.split("/"))
            or not any(root == "." or path.startswith(root + "/") for root in roots)):
        raise ValueError("invalid decision path")
    if row["symbol"] != "<module>" and any(
            not part.isidentifier() and part not in {"<lambda>", "<comp>"}
            for part in row["symbol"].split(".")):
        raise ValueError("invalid qualified symbol")
    if row["operation"] not in FLAGS_SLOT:
        raise ValueError("unsupported decision operation")
    if type(row["max_count"]) is not int or row["max_count"] < 1:
        raise ValueError("invalid max_count")
    pattern, flags = row["pattern"], row["flags"]
    if (not isinstance(flags, dict) or set(flags) != {"int"}
            or type(flags["int"]) is not int or flags["int"] < 0):
        raise ValueError("invalid flags")
    if not isinstance(pattern, dict) or len(pattern) != 1:
        raise ValueError("expected one literal pattern")
    kind, value = next(iter(pattern.items()))
    if not isinstance(value, str) or kind not in ("bytes", "str"):
        raise ValueError("invalid pattern literal")
    if kind == "bytes" and (len(value) % 2 or any(c not in "0123456789abcdef" for c in value)):
        raise ValueError("invalid pattern hex")


def identity(row):
    pattern, flags = row["pattern"], row["flags"]
    if isinstance(pattern, dict):
        kind, value = next(iter(pattern.items()))
        pattern = (kind, bytes.fromhex(value) if kind == "bytes" else value)
        flags = ("int", flags["int"])
    return (row["path"], row["symbol"], row["operation"], pattern, flags, row.get("uncertain", False))


# Bindings are sets of possible imports. None denotes a non-import or absent binding.
FLAGS = {"NOFLAG": 0, "T": 1, "TEMPLATE": 1, "I": 2, "IGNORECASE": 2, "L": 4, "LOCALE": 4,
         "M": 8, "MULTILINE": 8, "S": 16, "DOTALL": 16, "U": 32, "UNICODE": 32,
         "X": 64, "VERBOSE": 64, "DEBUG": 128, "A": 256, "ASCII": 256}
UNKNOWN = frozenset({None})


class _FinallyInput:
    """Stand for a preserved binding while walking one finally suite."""

    def __init__(self, incoming):
        self.incoming = incoming

    def resume(self, state, source):
        """Substitute just the values from the path being resumed."""
        return {name: (values - {self}) | source.get(name, UNKNOWN) if self in values else values
                for name, values in state.items()}


def _values(bindings, name):
    """Calls in cleanup can see all incoming paths, including exceptions."""
    values = bindings.get(name, UNKNOWN)
    for value in values:
        if isinstance(value, _FinallyInput):
            values = (values - {value}) | _values(value.incoming, name)
    return values


def resolved(node, bindings):
    if isinstance(node, ast.Name):
        return _values(bindings, node.id)
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
        return {node.attr if name == "re" else None for name in _values(bindings, node.value.id)}
    return UNKNOWN


def argument_key(node, *, kind, bindings) -> tuple:
    if node is None and kind == "flags":
        return ("int", 0)
    if isinstance(node, ast.Constant):
        value = node.value
        if kind == "pattern" and type(value) in (str, bytes):
            return (type(value).__name__, value)
        if kind == "flags" and type(value) is int and value >= 0:
            return ("int", value)
    if kind == "flags":
        values = {FLAGS.get(name) for name in resolved(node, bindings)}
        if len(values) == 1 and None not in values:
            return ("int", values.pop())
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
            left, right = (argument_key(part, kind=kind, bindings=bindings) for part in (node.left, node.right))
            if left[0] == right[0] == "int":
                return ("int", left[1] | right[1])
    return ("unresolved", ast.dump(node) if node is not None else "missing")


def arguments(node, operation):
    """Select argument expressions before evaluating any of their bindings."""
    keywords = {item.arg: item.value for item in node.keywords}
    slot = FLAGS_SLOT[operation] - 1
    positional = node.args
    pattern = positional[0] if positional else keywords.get("pattern")
    if (pattern is None or None in keywords or len(keywords) != len(node.keywords)
            or any(isinstance(arg, ast.Starred) for arg in positional)
            or positional and "pattern" in keywords or len(positional) > slot and "flags" in keywords):
        return ("unresolved", tuple(ast.dump(arg) for arg in [*positional, *node.keywords])), None
    flags = positional[slot] if len(positional) > slot else keywords.get("flags")
    return argument_key(pattern, kind="pattern", bindings={}), flags


class Locals(ast.NodeVisitor):
    """Collect this block's declarations without entering nested scopes."""

    def __init__(self):
        self.names = set()
        self.globals = set()
        self.nonlocals = set()

    def visit_Global(self, node):
        self.globals.update(node.names)

    def visit_Nonlocal(self, node):
        self.nonlocals.update(node.names)

    def visit_Name(self, node):
        if isinstance(node.ctx, (ast.Store, ast.Del)):
            self.names.add(node.id)

    def visit_AnnAssign(self, node):
        # Unlike x: T, (x): T does not declare x local despite its Store context.
        if isinstance(node.target, ast.Name) and not node.simple and node.value is None:
            self.visit(node.annotation)
        else:
            self.generic_visit(node)

    def visit_alias(self, node):
        self.names.add(node.asname or node.name.split(".")[0])

    def visit_ExceptHandler(self, node):
        if node.name:
            self.names.add(node.name)
        self.generic_visit(node)

    visit_MatchAs = visit_MatchStar = visit_ExceptHandler

    def visit_MatchMapping(self, node):
        if node.rest:
            self.names.add(node.rest)
        self.generic_visit(node)

    def visit_FunctionDef(self, node):
        self.names.add(node.name)
        for expr in node.decorator_list:
            self.visit(expr)
        self.visit(node.args)
        if node.returns:
            self.visit(node.returns)

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_ClassDef(self, node):
        self.names.add(node.name)
        for expr in [*node.decorator_list, *node.bases, *node.keywords]:
            self.visit(expr)

    def visit_Lambda(self, node):
        self.visit(node.args)

    def visit_comprehension(self, node):
        # The loop target is local to the comprehension. Walrus targets in
        # its filters and result still declare locals in the enclosing scope.
        self.visit(node.iter)
        for condition in node.ifs:
            self.visit(condition)


def joined(*states):
    """Collect possible imports, including absence on any incoming path."""
    states = [state for state in states if state is not None]
    if not states:
        return None
    return {key: set().union(*(state.get(key, UNKNOWN) for state in states))
            for key in set().union(*states)}


def _irrefutable(pattern):
    if isinstance(pattern, ast.MatchAs):
        return pattern.pattern is None or _irrefutable(pattern.pattern)
    return isinstance(pattern, ast.MatchOr) and any(map(_irrefutable, pattern.patterns))


def _may_interrupt(statement):
    """Nested try suites report exceptions after cleanup, imports per alias."""
    if isinstance(statement, (ast.Break, ast.Continue, ast.Pass, ast.Global, ast.Nonlocal,
                              ast.Try, ast.TryStar, ast.Import, ast.ImportFrom)):
        return False
    if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Constant):
        return any(not isinstance(target, ast.Name) for target in statement.targets)
    return isinstance(statement, ast.stmt)


class Reader(ast.NodeVisitor):
    """Follow imports within the current execution scope and join alternative bindings."""

    def __init__(self, path):
        self.path = path
        self.bindings = {}
        self.scope = []
        self.rows = []
        self.module = self.bindings
        self.class_outer = None
        self.interrupted = []
        self.breaks = []
        self.continues = []
        self.falls_through = True

    def block(self, statements):
        for statement in statements:
            if not self.falls_through:
                break
            if self.interrupted and _may_interrupt(statement):
                self._interrupt(self.bindings)
            self.visit(statement)

    def _interrupt(self, state):
        # Only the nearest suite sees a raw exception. Its cleanup may replace
        # bindings or redirect control before an enclosing handler sees it.
        if self.interrupted and state is not None:
            self.interrupted[-1] = joined(self.interrupted[-1], state)

    def visit_Module(self, node):
        self.block(node.body)

    def bind(self, name, value=None):
        self.bindings[name] = {value}

    def visit_Import(self, node):
        for item in node.names:
            self._interrupt(self.bindings)
            module = item.name if item.asname else item.name.partition(".")[0]
            self.bind(item.asname or module, "re" if module == "re" else None)

    def visit_ImportFrom(self, node):
        for item in node.names:
            self._interrupt(self.bindings)
            supported = not node.level and node.module == "re" and (item.name in FLAGS_SLOT or item.name in FLAGS)
            self.bind(item.asname or item.name, item.name if supported else None)

    def visit_Name(self, node):
        if isinstance(node.ctx, (ast.Store, ast.Del)):
            self.bind(node.id)

    def visit_Assign(self, node):
        self.visit(node.value)
        self.block(node.targets)

    def visit_NamedExpr(self, node):
        self.visit(node.value)
        self.visit(node.target)

    def visit_AugAssign(self, node):
        # A name's Store takes effect after the RHS. A receiver and index
        # are evaluated once, when loading the previous value.
        if isinstance(node.target, ast.Name):
            self.visit_NamedExpr(node)
        else:
            self.visit(node.target)
            self.visit(node.value)

    def visit_AnnAssign(self, node):
        if node.value:
            self.visit_NamedExpr(node)
        elif not isinstance(node.target, ast.Name):
            self.visit(node.target)
        # Keep calls in annotation syntax visible, but function-local
        # variable annotations do not execute their assignment expressions.
        before = self.outcome() if self.scope and self.class_outer is None else None
        self.visit(node.annotation)
        if before is not None:
            self.restore(before)

    def visit_Dict(self, node):
        for key, value in zip(node.keys, node.values):
            if key is not None:  # **mapping has only a value
                self.visit(key)
            self.visit(value)

    def visit_ExceptHandler(self, node):
        if node.type:
            self.visit(node.type)
        if node.name:
            self.bind(node.name)
        self.block(node.body)

    def visit_MatchAs(self, node):
        self.generic_visit(node)
        if node.name:
            self.bind(node.name)

    visit_MatchStar = visit_MatchAs

    def visit_MatchMapping(self, node):
        self.generic_visit(node)
        if node.rest:
            self.bind(node.rest)

    def nested(self, name, body, *, args=None, targets=(), is_class=False):
        outer, enclosing = self.bindings, self.class_outer
        interrupted, self.interrupted = self.interrupted, []
        inherited = enclosing if enclosing is not None else outer
        local = Locals()
        for statement in body:
            local.visit(statement)
        writes = ()
        if targets:
            # Only iteration variables shadow inherited names at entry.
            # Keep the expression writes separate until we leave this scope.
            names = local.names
            local = Locals()
            for target in targets:
                local.visit(target)
            writes = names - local.names
        self.bindings = inherited.copy()
        self.class_outer = inherited if is_class else None
        if not is_class:
            for key in local.names - local.globals - local.nonlocals:
                self.bind(key)
        for key in local.globals:
            self.bindings[key] = self.module.get(key, UNKNOWN)
        if args:
            for arg in (*args.posonlyargs, *args.args, *args.kwonlyargs, args.vararg, args.kwarg):
                if arg:
                    self.bind(arg.arg)
        self.scope.append(name)
        self.block(body)
        self.scope.pop()
        # The iterable may be empty or a generator left unconsumed.
        # Merge through each enclosing comprehension, never past a lambda.
        for key in writes:
            outer[key] = outer.get(key, UNKNOWN) | self.bindings.get(key, UNKNOWN)
        self.bindings, self.class_outer = outer, enclosing
        self.interrupted = interrupted
        self.falls_through = True

    def visit_arguments(self, node):
        self.block(node.defaults)
        self.block(value for value in node.kw_defaults if value is not None)
        # CPython evaluates annotations after defaults, with regular
        # positional parameters before positional-only parameters.
        for arg in (*node.args, *node.posonlyargs, node.vararg, *node.kwonlyargs, node.kwarg):
            if arg and arg.annotation:
                self.visit(arg.annotation)

    def visit_FunctionDef(self, node):
        self.block(node.decorator_list)
        self.visit(node.args)
        if node.returns:
            self.visit(node.returns)
        self.bind(node.name)
        self.nested(node.name, node.body, args=node.args)

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_ClassDef(self, node):
        self.block([*node.decorator_list, *node.bases, *node.keywords])
        self.nested(node.name, node.body, is_class=True)
        self.bind(node.name)

    def visit_Lambda(self, node):
        self.visit(node.args)
        self.nested("<lambda>", [node.body], args=node.args)

    def visit_ListComp(self, node):
        first, *rest = node.generators
        self.visit(first.iter)
        body = [first.target, *first.ifs]
        for generator in rest:
            body.extend([generator.iter, generator.target, *generator.ifs])
        body.extend([node.key, node.value] if isinstance(node, ast.DictComp) else [node.elt])
        self.nested("<comp>", body, targets=[g.target for g in node.generators])

    visit_DictComp = visit_SetComp = visit_GeneratorExp = visit_ListComp

    def outcome(self):
        return self.bindings.copy() if self.falls_through else None

    def restore(self, state):
        self.falls_through = state is not None
        if not self.falls_through:
            return
        # Keep the module dictionary shared with nested global declarations.
        self.bindings.clear()
        self.bindings.update(state)

    def alternatives(self, *branches):
        start = self.bindings.copy()
        outcomes = []
        for branch in branches:
            self.restore(start)
            self.block(branch)
            outcomes.append(self.outcome())
        self.restore(joined(*outcomes))

    def visit_If(self, node):
        self.visit(node.test)
        self.alternatives(node.body, node.orelse)

    def visit_IfExp(self, node):
        self.visit(node.test)
        self.alternatives([node.body], [node.orelse])

    def _short_circuit(self, operands):
        # Only the continuing path reaches each next operand. Join the
        # skipped suffixes once, after reading the entire chain.
        skipped = None
        for operand in operands:
            skipped = joined(skipped, self.bindings)
            self.visit(operand)
        if skipped is not None:
            self.restore(joined(skipped, self.bindings))

    def visit_BoolOp(self, node):
        self.visit(node.values[0])
        self._short_circuit(node.values[1:])

    def visit_Compare(self, node):
        self.visit(node.left)
        self.visit(node.comparators[0])
        self._short_circuit(node.comparators[1:])

    def visit_Assert(self, node):
        self.visit(node.test)
        if node.msg:
            success = self.outcome()
            self.visit(node.msg)
            self._interrupt(self.bindings)
            self.restore(success)

    def visit_With(self, node):
        first_break, first_continue = len(self.breaks), len(self.continues)
        for index, item in enumerate(node.items):
            # Entry can fail before the manager can suppress anything. An
            # earlier manager can suppress failure of any later entry.
            if index:
                self._interrupt(self.bindings)
            self.visit(item.context_expr)
            self._interrupt(self.bindings)
            if not index:
                self.interrupted.append(None)
            if item.optional_vars:
                if not isinstance(item.optional_vars, ast.Name):
                    self._interrupt(self.bindings)
                self.visit(item.optional_vars)
        self.block(node.body)
        suppressed = self.interrupted.pop()
        # An exit method can itself raise, even during a loop transfer.
        normal = joined(self.outcome(), suppressed)
        exiting = joined(normal, *self.breaks[first_break:], *self.continues[first_continue:])
        self._interrupt(exiting)
        self.restore(exiting if len(node.items) > 1 else normal)

    visit_AsyncWith = visit_With

    def visit_For(self, node):
        self.visit(node.iter)
        self.loop(node, [node.target, *node.body])

    visit_AsyncFor = visit_For

    def visit_While(self, node):
        self.loop(node, node.body, test=node.test)

    def visit_Break(self, node):
        self.breaks.append(self.bindings.copy())
        self.falls_through = False

    def visit_Continue(self, node):
        self.continues.append(self.bindings.copy())
        self.falls_through = False

    def loop(self, node, body, test=None):
        outer_breaks, outer_continues = self.breaks, self.continues
        entry = self.bindings.copy()
        first_row = len(self.rows)
        # Each name is either preserved or bound to a fixed value. One
        # back-edge therefore supplies every possibility for later iterations.
        for iteration in range(2):
            self.breaks, self.continues = [], []
            self._interrupt(self.bindings)
            if test is not None:
                self.visit(test)
            exhausted = self.bindings.copy()
            self.block(body)
            if iteration:
                break
            header = joined(entry, self.outcome(), *self.continues)
            if header == entry:
                break
            del self.rows[first_row:]
            self.restore(header)
        breaks = self.breaks
        self.breaks, self.continues = outer_breaks, outer_continues
        self.restore(exhausted)
        self.block(node.orelse)
        if breaks:
            self.restore(joined(self.outcome(), *breaks))

    def visit_Try(self, node):
        first_break, first_continue = len(self.breaks), len(self.continues)
        self.interrupted.append(None)
        self.block(node.body)
        handler_entry = self.interrupted[-1]
        self.block(node.orelse)
        outcomes = [self.outcome()]
        # A subgroup can run after earlier except* handlers, even if one
        # raised partway through. Ordinary handlers share only the try input.
        for handler in node.handlers:
            if handler_entry is None:
                break
            self.restore(handler_entry)
            self.interrupted.append(None)
            self.visit(handler)
            outcomes.append(self.outcome())
            raised = self.interrupted.pop()
            self._interrupt(raised)
            if isinstance(node, ast.TryStar):
                handler_entry = joined(handler_entry, raised, outcomes[-1])
                # An unmatched subgroup can still escape a completed handler.
                self._interrupt(outcomes[-1])
        interrupted = self.interrupted.pop()
        normal = joined(*outcomes)
        if node.finalbody:
            self._cleanup(node.finalbody, normal, interrupted, first_break, first_continue)
        else:
            self._interrupt(interrupted)
            self.restore(normal)

    visit_TryStar = visit_Try

    def _cleanup(self, body, normal, interrupted, first_break, first_continue):
        # Only transfers from this try cross its cleanup. Read calls once
        # against all inputs, but keep each outgoing path's bindings separate.
        breaks, continues = self.breaks[first_break:], self.continues[first_continue:]
        del self.breaks[first_break:]
        del self.continues[first_continue:]
        incoming = joined(normal, interrupted, *breaks, *continues)
        marker = _FinallyInput(incoming)
        self.restore({name: {marker} for name in incoming})
        self.interrupted.append(None)
        self.block(body)
        raised = self.interrupted.pop()
        if raised is not None:
            self._interrupt(marker.resume(raised, incoming))

        # Transfers originating in finally replace the pending destination.
        for exits, start in ((self.breaks, first_break), (self.continues, first_continue)):
            exits[start:] = [marker.resume(state, incoming) for state in exits[start:]]
        if self.falls_through:
            if interrupted is not None:
                self._interrupt(marker.resume(self.bindings, interrupted))
            self.breaks.extend(marker.resume(self.bindings, state) for state in breaks)
            self.continues.extend(marker.resume(self.bindings, state) for state in continues)
            self.restore(marker.resume(self.bindings, normal) if normal is not None else None)

    def visit_Match(self, node):
        self.visit(node.subject)
        branches = [[case] for case in node.cases]
        last = node.cases[-1]
        if last.guard or not _irrefutable(last.pattern):
            branches.append([])
        self.alternatives(*branches)

    def visit_match_case(self, node):
        self.visit(node.pattern)
        if node.guard:
            self.visit(node.guard)
        self.block(node.body)

    def visit_Call(self, node):
        names = resolved(node.func, self.bindings)
        selected = {op: arguments(node, op) for op in sorted(names & FLAGS_SLOT.keys())}
        if not selected:
            return self.generic_visit(node)
        # The callable is already loaded. Resolve each flag at its own
        # argument position, before any subsequent argument can rebind it.
        self.visit(node.func)
        flag_nodes = {flags for _, flags in selected.values()}
        flag_keys = {None: ("int", 0)}
        for expr in [*node.args, *(item.value for item in node.keywords)]:
            if expr in flag_nodes:
                flag_keys[expr] = argument_key(expr, kind="flags", bindings=self.bindings)
            self.visit(expr)
        for operation, (pattern, flags) in selected.items():
            self.rows.append(dict(path=self.path, symbol=".".join(self.scope) or "<module>", operation=operation,
                                  pattern=pattern, flags=flag_keys[flags], uncertain=len(names) > 1,
                                  line=node.lineno, column=node.col_offset))


def resolve_calls(tree, *, path):
    reader = Reader(path)
    reader.visit(tree)
    return reader.rows


def calls(path: str, data: bytes) -> list[dict]:
    tree = ast.parse(data, filename=path)
    encoding, _ = tokenize.detect_encoding(io.BytesIO(data).readline)
    lines = data.decode(encoding).replace("\r\n", "\n").replace("\r", "\n").split("\n")
    rows = resolve_calls(tree, path=path)
    for row in rows:
        line = lines[row["line"] - 1].encode()
        row["column"] = 1 + len(line[:row["column"]].decode())
    return rows


def increases(before, after, *, decisions):
    approvals = {identity(row): row for row in decisions}
    baseline = Counter(map(identity, before))
    totals = Counter(map(identity, after))
    seen = Counter()
    for row in sorted(after, key=lambda item: (item["path"], item["line"], item["column"])):
        key = identity(row)
        seen[key] += 1
        if seen[key] > baseline[key]:
            decision = approvals.get(key, {})
            review = decision.get("review") if seen[key] <= decision.get("max_count", 0) else None
            yield dict(row, ordinal=seen[key], total=totals[key]), review


def findings(before, after, *, decisions) -> list[dict]:
    return [row for row, review in increases(before, after, decisions=decisions) if not review]


def entries(repo, rev, *paths, recursive=False):
    result = {}
    args = ("-rzt",) if recursive else ("-z",)
    for row in git(repo, "--literal-pathspecs", "ls-tree", *args, rev, "--", *paths).split(b"\0"):
        if row:
            metadata, raw = row.split(b"\t", 1)
            mode, _, oid = metadata.decode().split()
            result[os.fsdecode(raw)] = mode, oid
    return result


def regular(files, name):
    entry = files.get(name)
    if not entry or entry[0] not in ("100644", "100755"):
        raise ValueError(f"restore regular file {name}")
    return entry[1]


def blob(repo, oid, name):
    try:
        return git(repo, "cat-file", "blob", oid)
    except ValueError as exc:
        raise ValueError(f"fetch missing blob for {name}: {exc}") from exc


def scan(repo, prefix, rev, policy):
    files = entries(repo, rev, *([str(prefix)] if prefix.parts else []), recursive=True)
    rows = []
    for root in policy["roots"]:
        directory = prefix / root
        for part in (directory, *directory.parents):
            if str(part) in files and files[str(part)][0] != "040000":
                raise ValueError(f"restore tree at {part}")
    for name in policy["inventory"]:
        blob(repo, regular(files, str(prefix / name)), name)
    for path, (mode, oid) in files.items():
        # Recursive ls-tree with -t also emits the ancestors of a nested prefix.
        if mode == "040000":
            continue
        name = Path(path).relative_to(prefix)
        if not any(name.is_relative_to(root) for root in policy["roots"]):
            continue
        if mode == "160000":
            raise ValueError(f"cannot review gitlink {path}")
        if path.endswith(".py"):
            data = blob(repo, regular(files, path), path)
            try:
                rows.extend(calls(str(name), data))
            except (ValueError, LookupError, SyntaxError, RecursionError) as exc:
                raise ValueError(f"repair Python source {name}: {exc}") from exc
    return rows


@cache
def inventory_entry(repo, rev, path):
    entry = entries(repo, rev, path).get(path)
    if entry and entry[0] != "160000":
        try:
            git(repo, "cat-file", "-e", entry[1])
        except ValueError as exc:
            raise ValueError(f"fetch missing inventory object for {path}") from exc
    return entry


def ancestry(repo, *revisions):
    history = git(repo, "rev-list", "--topo-order", "--parents", *revisions)
    for row in history.decode().splitlines():
        commit, *parents = row.split()
        yield commit, parents


def historical_entry(repo, bases, *, path):
    """Return the last shared inventory value or mark incomparable changes."""
    values = {inventory_entry(repo, rev, path) for rev in bases}
    if len(values) == 1:
        return values.pop()
    # Children precede their parents. Once a change survives, none of its
    # ancestors can survive, even along a different branch of the graph.
    superseded = set()
    surviving = set()
    for commit, parents in ancestry(repo, *bases):
        if commit not in superseded:
            value = inventory_entry(repo, commit, path)
            if not parents and value is None:
                continue
            if parents and all(inventory_entry(repo, p, path) == value for p in parents):
                continue
            surviving.add(value)
        superseded.update(parents)
    return surviving.pop() if len(surviving) == 1 else Ellipsis


def merge_bases(repo, target, commit):
    result = git(repo, "merge-base", "--all", target, commit, optional=True)
    return result.decode().split() if result else []


def inventory_events(repo, *, target, tip, base, paths) -> list[dict]:
    events = {path: dict(path=path, changed=False, history=False, uncertain=set()) for path in paths}
    for path in paths:
        events[path]["changed"] = inventory_entry(repo, base, path) != inventory_entry(repo, tip, path)
    for commit, parents in ancestry(repo, tip, "^" + target):
        bases = parents
        if len(parents) > 1:
            bases = merge_bases(repo, target, commit)
        for path, event in events.items():
            previous = historical_entry(repo, bases, path=path) if bases else None
            current = inventory_entry(repo, commit, path)
            if previous is Ellipsis:
                event["uncertain"].update(bases)
            elif previous != current:
                event["history"] = True
    return list(events.values())


def compare(repo, prefix, *, target, tip, tree) -> int:
    name = str(prefix / POLICY)
    bases = merge_bases(repo, target, tip)
    policies = {rev: entries(repo, rev, name) for rev in dict.fromkeys([target, *bases, tree])}
    if len(bases) != 1:
        if not any(policies.values()) and not isinstance(repo, Pending):
            print("regex review unselected")
            return 0
        raise ValueError("fetch history and reconcile to obtain one merge base")
    base = bases[0]
    if not policies[base] and not policies[target]:
        print("regex review pending" if policies[tree] else "regex review unselected")
        return 0
    if git(repo, "rev-parse", "--is-shallow-repository").strip() == b"true":
        raise ValueError("fetch complete protected history")
    if (not policies[base] or not policies[target]
            or regular(policies[base], name) != regular(policies[target], name)):
        raise ValueError(f"reconcile {POLICY} with the integration target")
    try:
        policy = read_policy(blob(repo, regular(policies[target], name), name))
    except ValueError as exc:
        raise ValueError(f"repair {POLICY}: {exc}") from exc
    before = scan(repo, prefix, base, policy)
    after = scan(repo, prefix, tree, policy)
    paths = {str(prefix / path): path for path in policy["inventory"]}
    for event in inventory_events(repo, target=target, tip=tip, base=base, paths=paths):
        path = event["path"]
        labels = []
        if event["changed"]:
            labels.append("changed")
        if event["history"]:
            labels.append("history")
        if event["uncertain"]:
            labels.append("uncertain bases " + " ".join(sorted(event["uncertain"])))
        if labels:
            print(f"regex inventory {', '.join(labels)}: {paths[path]}")
    status = 0
    for row, review in increases(before, after, decisions=policy["decisions"]):
        labels = []
        if review:
            labels.append("covered by " + review)
        else:
            status = 1
        if "unresolved" in (row["pattern"][0], row["flags"][0]):
            labels.append("unresolved")
        if row["uncertain"]:
            labels.append("uncertain")
        print(f"{row['path']}:{row['line']}:{row['column']} {row['symbol']} {row['operation']} "
              f"occurrence {row['ordinal']} of {row['total']}", *labels)
    return status
