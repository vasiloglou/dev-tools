"""Compare the live trial with the separately approved answer key."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import run


KEY = json.loads((run.HERE / "expected.json").read_text())


def compare_path(actual, expected):
    return 0 if actual == expected else 1


def verify(layout):
    moved = layout == "relocated"
    rename = KEY["rename"] if moved else {}
    package = KEY["relocated_package" if moved else "flat_package"]
    src = Path("src" if moved else ".")
    def unit(name):
        return ".".join([package, *(rename.get(part, part) for part in name.split("."))])

    def short_site(identity):
        file, line, *_ = identity.rsplit(":", 3)
        return f"{Path(file).stem}:{line}"

    def site_name(short):
        module, line = short.split(":")
        return f"{rename.get(module, module)}:{line}"

    with tempfile.TemporaryDirectory() as temp:
        checkout = Path(temp) / "input"
        shutil.copytree(run.HERE / layout, checkout)
        names = {unit(name) for profile in KEY["profiles"] for name in profile["reachable"]}
        for profile in KEY["profiles"]:
            root = unit(profile["root"])
            code, result = run.checked_query(checkout, src, root)
            assert code == KEY["normal_exit"], result
            assert result["snapshot"] == KEY["source_manifests"][layout]
            reached = {unit(name) for name in profile["reachable"]}
            assert set(result["reachable"]) == reached
            assert {short_site(i) for i in result["gaps"]} == {site_name(i) for i in profile["gap_sites"]}
            assert set(result["candidates"]) == (set() if result["gaps"] else names - reached)
            assert result["candidate_status"] == ("unknown dispatch" if result["gaps"] else "outside modeled paths")

            observed = set()
            for identity, row in result["sites"].items():
                file = identity.rsplit("-", 1)[0]
                path, first, column = file.rsplit(":", 2)
                last, stop = identity.rsplit("-", 1)[1].split(":")
                assert first == last  # Every locked expression is single-line.
                source = (checkout / path).read_bytes().splitlines()[int(first)-1]
                assert source[int(column):int(stop)].decode() == row["expression"]
                observed.add((short_site(identity), row["owner"], row["target"]))
            assert observed == {(site_name(s), unit(owner), unit(target) if target else None)
                                for s, owner, target, kind in KEY["call_sites"]}
            for target, proof in result["witnesses"].items():
                head = root
                for identity in proof:
                    row = result["sites"][identity]
                    assert row["owner"] == head
                    head = row["target"]
                assert head == target

            if profile == KEY["profiles"][0]:
                reference = [site_name(s) for s in KEY["witness_sites_for_leaf"]]
                path = result["witnesses"][unit("steps.leaf")]
                assert compare_path([short_site(i) for i in path], reference) == 0
                original = result

        root = unit(KEY["profiles"][0]["root"])
        for kwargs, reason in [({"max_rows": 0}, "output-limit"),
                               ({"relations": ("unknown_relation",)}, "unavailable")]:
            code, result = run.checked_query(checkout, src, root, **kwargs)
            assert code == 2 and reason in result["reason"] and "candidates" not in result
        for status in KEY["controls"]["status_consumer"]["inputs"]:
            with patch.object(run.api, "check_with_extensions", return_value={
                "extensions": [{"fact_type": "reachable", "status": status}]
            }):
                code, result = run.checked_query(checkout, src, root)
            assert code == 2 and status in result["reason"] and "candidates" not in result

        def missing_disposition(*args):
            definitions, inventory, sites, implicit = run.extract(*args)
            del sites[next(i for i, row in sites.items() if row["owner"] == unit("front.receiver_root"))]
            return definitions, inventory, sites, implicit
        code, result = run.checked_query(checkout, src, unit("front.receiver_root"), extractor=missing_disposition)
        assert code == 2 and "inventory" in result["reason"] and "candidates" not in result

        bridge_site = original["witnesses"][unit("steps.leaf")][-1]
        file, line, column = bridge_site.rsplit("-", 1)[0].rsplit(":", 2)
        stop = int(bridge_site.rsplit(":", 1)[1])
        path = checkout / file
        lines = path.read_bytes().splitlines(keepends=True)
        index = int(line) - 1
        lines[index] = lines[index][:int(column)] + b"7" + lines[index][stop:]
        path.write_bytes(b"".join(lines))
        try:
            run.verify_snapshot(checkout, original["snapshot"])
        except run.Incomplete as error:
            assert "different source snapshot" in str(error)
        else:
            raise AssertionError("stale witness accepted after edit")
        code, cut = run.checked_query(checkout, src, root)
        assert code == 0 and set(cut["reachable"]) == {unit(n) for n in KEY["controls"]["remove_bridge_call"]["reachable"]}
        actual = [short_site(i) for i in cut["witnesses"].get(unit("steps.leaf"), [])]
        red = subprocess.run([sys.executable, "-B", __file__, "--compare", json.dumps(actual),
                              json.dumps(reference)], check=False)
        assert red.returncode == KEY["controls"]["remove_bridge_call"]["original_positive_assertion_exit"]
        print(f"{layout}: 4 roots, 8 source sites, 2-hop witness; cut comparison exit {red.returncode}; incomplete controls exit 2")


def check_implicit_dispatch():
    with tempfile.TemporaryDirectory() as temp:
        checkout = Path(temp)
        source = checkout / "hooks.py"
        cases = {"prop": "return x.value", "op": "return x + 1",
                 "truth": "if x: return 1", "negate": "return -x",
                 "choose": "return x or 0", "compare": "return x < 0"}
        source.write_text("def hidden(): return 19\n" + "".join(
            f"def {name}(x):\n    {body}\n" for name, body in cases.items()))
        for name in cases:
            root = "hooks." + name
            code, result = run.checked_query(checkout, Path("."), root)
            assert code == 0 and result["candidates"] == [], (root, result)
            assert result["candidate_status"] == "unknown dispatch"
            assert any(site["owner"] == root for site in result["implicit_gaps"].values())
        _, clean = run.checked_query(checkout, Path("."), "hooks.hidden")
        assert not clean["implicit_gaps"] and "hooks.prop" in clean["candidates"]


def check_unicode_manifest():
    sources = {Path("café.py"): b""}
    canonical = '{"café.py":"' + hashlib.sha256(b"").hexdigest() + '"}'
    assert run.manifest(sources) == hashlib.sha256(canonical.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("verification requires enabled assertions")
    if sys.argv[1:2] == ["--compare"]:
        raise SystemExit(compare_path(json.loads(sys.argv[2]), json.loads(sys.argv[3])))
    for layout in KEY["source_manifests"]:
        verify(layout)
    check_implicit_dispatch()
    check_unicode_manifest()
    print("review controls: six implicit dispatch forms, isolated root and Unicode manifest verified")
