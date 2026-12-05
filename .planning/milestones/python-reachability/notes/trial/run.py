"""Read-only, function-level reachability trial. Run in the pinned GND environment."""
import argparse
import ast
import hashlib
import importlib.util
import io
import json
import tempfile
import tokenize
from pathlib import Path

from gnd import api


HERE = Path(__file__).resolve().parent
MODEL = HERE / "model.orm.json"


class Incomplete(ValueError):
    """The trial cannot justify an answer for these inputs."""


def read_sources(checkout):
    return {p.relative_to(checkout): p.read_bytes() for p in sorted(checkout.rglob("*.py"))}


def manifest(sources):
    hashes = {p.as_posix(): hashlib.sha256(raw).hexdigest() for p, raw in sources.items()}
    return hashlib.sha256(json.dumps(hashes, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()


def verify_snapshot(checkout, revision):
    if manifest(read_sources(checkout)) != revision:
        raise Incomplete("witness belongs to a different source snapshot")


def site_id(path, node):
    return f"{path}:{node.lineno}:{node.col_offset}-{node.end_lineno}:{node.end_col_offset}"


def extract(sources, source_dir):
    """Support plain module functions and explicit from-imports; bound the trial grammar."""
    definitions = set()
    sites = {}
    inventory = set()
    implicit = {}
    bindings = {}
    for path, raw in sources.items():
        if not path.is_relative_to(source_dir):
            continue
        parts = list(path.relative_to(source_dir).with_suffix("").parts)
        initializer = parts[-1] == "__init__"
        if initializer:
            parts.pop()
        mod = ".".join(parts)
        if not mod or mod in bindings:
            raise Incomplete(f"ambiguous module: {path}")
        names = bindings[mod] = {}
        encoding, _ = tokenize.detect_encoding(io.BytesIO(raw).readline)
        source = raw.decode(encoding)
        tree = ast.parse(source, filename=str(path))
        inventory.update(site_id(path, n) for n in ast.walk(tree) if isinstance(n, ast.Call))
        for item in tree.body:
            if isinstance(item, ast.Expr) and isinstance(item.value, ast.Constant):
                continue
            if isinstance(item, ast.ImportFrom):
                package = mod if initializer else mod.rpartition(".")[0]
                origin = importlib.util.resolve_name("." * item.level + (item.module or ""), package)
                for alias in item.names:
                    name = alias.asname or alias.name
                    if name in names or name == "*":
                        raise Incomplete(f"ambiguous import: {path}:{item.lineno}")
                    names[name] = f"{origin}.{alias.name}"
                continue
            if not isinstance(item, ast.FunctionDef) or item.name in names:
                raise Incomplete(f"unsupported module statement: {path}:{item.lineno}")
            owner = names[item.name] = f"{mod}.{item.name}"
            definitions.add(owner)
            # Function defaults, decorators and nested scopes require separate execution owners.
            args = item.args
            if (item.decorator_list or args.defaults or any(args.kw_defaults) or
                    item.returns or getattr(item, "type_params", ()) or
                    any(n.annotation for n in ast.walk(args) if isinstance(n, ast.arg))):
                raise Incomplete(f"unsupported definition-time evaluation: {owner}")
            local = {n.arg for n in ast.walk(args) if isinstance(n, ast.arg)}
            for statement in item.body:
                for n in ast.walk(statement):
                    if isinstance(n, (ast.stmt, ast.expr)) and not isinstance(n, (
                        ast.If, ast.Return, ast.Expr, ast.Pass, ast.Name, ast.Call, ast.Attribute,
                        ast.Constant, ast.Compare, ast.BinOp, ast.UnaryOp, ast.BoolOp,
                    )):
                        raise Incomplete(f"unsupported function syntax: {owner}:{n.lineno}")
                    # A read, operator or truth test can invoke a caller-supplied Python method.
                    if isinstance(n, (ast.Attribute, ast.BinOp, ast.Compare, ast.UnaryOp, ast.BoolOp, ast.If)):
                        site = n.test if isinstance(n, ast.If) else n
                        if not isinstance(site, ast.Constant):
                            implicit["implicit:" + site_id(path, site)] = {
                                "owner": owner, "expression": ast.get_source_segment(source, site),
                            }
                    if isinstance(n, ast.Call):
                        name = n.func.id if isinstance(n.func, ast.Name) and n.func.id not in local else None
                        sites[site_id(path, n)] = {
                            "owner": owner, "name": name, "module": mod,
                            "expression": ast.get_source_segment(source, n),
                        }
    for row in sites.values():
        target = bindings[row.pop("module")].get(row.pop("name"))
        row["target"] = target if target in definitions else None
    return definitions, inventory, sites, implicit


def checked_rows(extensions):
    for relation in extensions:
        if relation["status"] != "complete":
            raise Incomplete(f"{relation['fact_type']}: {relation['status']}")
    return {relation["fact_type"]: relation["rows"] for relation in extensions}


def witness_sites(pop, directory, target):
    request = directory / "targets.json"
    request.write_text(json.dumps({"version": 1, "targets": [
        {"fact_type": "reachable", "tuple": [{"primitive": "String", "value": target}]}
    ]}))
    result = api.witness(MODEL, pop, request)
    if result["exit_code"] or result["results"][0]["status"] != "proved" or not result.get("certificate"):
        raise Incomplete(f"witness unavailable: {target}")
    nodes = {node["id"]: node for node in result["certificate"]["nodes"]}
    pending = [result["results"][0]["root"]]
    path = []
    while pending:
        node = nodes[pending.pop()]
        if node["kind"] == "base" and node["fact_type"] == "calls":
            path.append(node["tuple"][1]["value"])
        pending.extend(reversed(node.get("premises", [])))
    return path


def query(checkout, source_dir, root, *, max_rows=1000, relations=("reachable", "reachable_gap"),
          extractor=extract):
    sources = read_sources(checkout)
    revision = manifest(sources)
    functions, inventory, sites, implicit = extractor(sources, source_dir)
    if root not in functions:
        raise Incomplete(f"unknown root: {root}")
    if inventory != sites.keys():
        raise Incomplete("call inventory differs from dispositions")
    facts = {"entry": [{"owner": root}], "calls": [], "gap": []}
    for identity, row in sites.items():
        fact = {"owner": row["owner"], "site": identity}
        if row["target"] is None:
            facts["gap"].append(fact)
        else:
            facts["calls"].append(dict(fact, target=row["target"]))
    facts["gap"].extend({"owner": row["owner"], "site": site} for site, row in implicit.items())
    population = {"format_version": 2, "instances": {}, "facts": facts,
                  "population": {"model_id": "urn:python-reachability:trial:1", "model": MODEL.name,
                                 "source": "fixture", "covers": list(facts)}}
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        pop = directory / "input.pop.json"
        pop.write_text(json.dumps(population))
        result = api.check_with_extensions(MODEL, pop, fact_types=list(relations), max_rows=max_rows)
        rows = checked_rows(result["extensions"])
        reached = sorted(row["owner"] for row in rows["reachable"])
        gaps = sorted(row["site"] for row in rows["reachable_gap"])
        paths = {target: witness_sites(pop, directory, target) for target in reached}
    verify_snapshot(checkout, revision)
    return {"status": "complete", "snapshot": revision, "root": root, "reachable": reached,
            "sites": sites, "witnesses": paths, "gaps": [site for site in gaps if site in sites],
            "implicit_gaps": {site: implicit[site] for site in gaps if site in implicit},
            "candidate_status": "unknown dispatch" if gaps else "outside modeled paths",
            "candidates": [] if gaps else sorted(functions.difference(reached))}


def checked_query(*args, **kwargs):
    try:
        return 0, query(*args, **kwargs)
    except (Incomplete, OSError, SyntaxError, UnicodeError, ImportError) as error:
        return 2, {"status": "incomplete", "reason": str(error)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    select = parser.add_mutually_exclusive_group(required=True)
    select.add_argument("--case", choices=["chain", "relocated"])
    select.add_argument("--checkout", type=Path)
    parser.add_argument("--source-dir", type=Path, default=Path("."))
    parser.add_argument("--root")
    args = parser.parse_args()
    if args.case:
        presets = {"chain": (".", "sample.front.entry"), "relocated": ("src", "parcel.api.start")}
        source_dir, root = presets[args.case]
        outcome = checked_query(HERE / args.case, Path(source_dir), args.root or root)
    elif args.root:
        outcome = checked_query(args.checkout, args.source_dir, args.root)
    else:
        parser.error("--checkout requires --root")
    exit_code, report = outcome
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(exit_code)
