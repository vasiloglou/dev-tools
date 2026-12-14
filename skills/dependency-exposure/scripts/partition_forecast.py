"""Prepare and evaluate a hidden partition experiment using only JSON on stdin.

Keep the pins in independent custody. A digest checks consistency, never
chronology, truth, consent or concealment. See references/forecast.md.
"""
from collections import Counter
from hashlib import sha256
import json
import re
import sys


METHOD = "partition-v1"
QUESTION = ("Which plans may need a shared primitive, or which role is missing? "
            "Suggest a grouping or order with a falsifiable reason. Use no tools. "
            "Give at most two risks or abstain.")
SLOTS = [1, 2, 3]
KINDS = ("read", "symbol", "import")
CLAIM_FIELDS = "pair interface role mechanism"


class Invalid(ValueError):
    """Only fixed diagnostics may cross the private input boundary."""


def require(condition, message="invalid field"):
    if not condition:
        raise Invalid(message)


def fields(obj, names):
    require(isinstance(obj, dict) and obj.keys() == set(names.split()), "missing or unexpected fields")


def unique(items):
    obj = dict(items)
    require(len(obj) == len(items), "duplicate JSON key")
    return obj


def rows(value):
    require(isinstance(value, list), "expected an array")
    return value


def digest(value):
    return sha256((json.dumps(value, sort_keys=True, indent=2) + "\n").encode()).hexdigest()


def check_pin(value, expected):
    require(digest(value) == expected, "digest mismatch")


def hex_id(value, size=64):
    require(isinstance(value, str) and len(value) == size and re.fullmatch("[0-9a-f]+", value),
            "invalid digest or commit")


def text(value):
    require(isinstance(value, str) and value.isprintable() and value.strip() == value and value,
            "expected nonempty text")


def free_text(value):
    require(isinstance(value, str) and value.strip()
            and all(c.isprintable() or c in "\r\n\t" for c in value), "expected nonempty free text")


def path(value, *, scope=False):
    text(value)
    name = value.removesuffix("/") if scope else value
    require(not re.search(r"[:\\]", name)
            and all(part.casefold() not in ("", ".", "..", ".git") for part in name.split("/")),
            "expected a safe relative path")


def identifier(value):
    text(value)
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", value), "invalid identifier")


def validate_snapshot(snap):
    fields(snap, "source project attempt first_attempt binding input_id files")
    require(snap["source"] in ("synthetic", "live") and type(snap["first_attempt"]) is bool)
    identifier(snap["project"])
    attempt = snap["attempt"]
    path(attempt)
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", attempt) and ".." not in attempt,
            "invalid attempt")
    binding = snap["binding"]
    fields(binding, "repository base phase wave source_root plans")
    check_pin(binding, snap["input_id"])
    hex_id(binding["repository"])
    require(isinstance(binding["base"], str) and len(binding["base"]) in (40, 64))
    hex_id(binding["base"], len(binding["base"]))
    # Only the preview's canonical spelling can identify a phase in a pinned binding.
    phase = binding["phase"]
    require(isinstance(phase, str) and re.fullmatch(
        r"(?:[0-9]{2}|[1-9][0-9]{2,})(?:\.(?:0|[1-9][0-9]*)){0,3}", phase), "invalid preview phase")
    require(type(binding["wave"]) is int and binding["wave"] > 0)
    if binding["source_root"] != ".":
        path(binding["source_root"])
    roster, paths = set(), set()
    for plan in rows(binding["plans"]):
        fields(plan, "id path sha256")
        identifier(plan["id"])
        path(plan["path"])
        hex_id(plan["sha256"])
        require(plan["id"] not in roster and plan["path"] not in paths, "duplicate plan")
        roster.add(plan["id"])
        paths.add(plan["path"])
    files = snap["files"]
    require(roster and isinstance(files, dict) and files.keys() == roster, "roster mismatch")
    for scopes in files.values():
        require(rows(scopes), "missing plan context")
        for scope in scopes:
            path(scope, scope=True)
    return roster


def packet(value):
    """Bind the wave-exposure preview identity and approved context before observation."""
    fields(value, "snapshot snapshot_sha256")
    snap = value["snapshot"]
    check_pin(snap, value["snapshot_sha256"])
    validate_snapshot(snap)
    pkt = dict(method=METHOD, question=QUESTION, slots=SLOTS, snapshot=snap)
    return dict(packet=pkt, packet_sha256=digest(pkt))


def validate_packet(pkt, expected):
    check_pin(pkt, expected)
    fields(pkt, "method question slots snapshot")
    require(pkt["method"] == METHOD and pkt["question"] == QUESTION and pkt["slots"] == SLOTS
            and all(type(i) is int for i in pkt["slots"]), "changed method, question or slots")
    return validate_snapshot(pkt["snapshot"])


def direction(pair, roster):
    require(len(rows(pair)) == 2 and all(isinstance(p, str) and p in roster for p in pair)
            and pair[0] != pair[1], "expected two distinct original plans")
    return tuple(pair)


def identity(row, roster):
    """Validate the optional pair separately from the exact repair triplet."""
    if row["pair"] is not None:
        direction(row["pair"], roster)
    for field in ("interface", "role", "mechanism"):
        text(row[field])
    return row["interface"], row["role"], row["mechanism"]


def validate_call(call, packet_hash, roster, slot=None):
    fields(call, "packet_sha256 submission")
    require(call["packet_sha256"] == packet_hash, "call belongs to another packet")
    body = call["submission"]
    fields(body, "call status risks")
    number, status, risks = body["call"], body["status"], rows(body["risks"])
    require(type(number) is int and number in SLOTS and (slot is None or number == slot),
            "wrong call slot")
    require(status in ("ok", "failed", "missing") and len(risks) <= 2
            and (status == "ok" or not risks), "invalid status or risk count")
    for risk in risks:
        fields(risk, CLAIM_FIELDS + " reason partition")
        free_text(risk["reason"])
        free_text(risk["partition"])
        identity(risk, roster)
    return body


def seal(value):
    """Return only the digest of one numbered call bound to its packet."""
    fields(value, "packet packet_sha256 submission")
    roster = validate_packet(value["packet"], value["packet_sha256"])
    call = dict(packet_sha256=value["packet_sha256"], submission=value["submission"])
    validate_call(call, value["packet_sha256"], roster)
    return {"sha256": digest(call)}


def bound(data, pins, name, schema):
    item = data[name]
    check_pin(item, pins[name])
    fields(item, "packet_sha256 coverage " + schema)
    require(item["packet_sha256"] == pins["packet"], "evidence belongs to another packet")
    require(item["coverage"] in ("complete", "partial", "unknown"), "invalid coverage")
    return item


def rule_sets(rules, roster):
    pairs = {name: set() for name in ("prerequisites", "overlap", *KINDS)}
    keys = {kind: set() for kind in KINDS}
    require(rules["coverage"] != "unknown", "supply a preview or mark it partial")
    for pair in rows(rules["prerequisites"]):
        pairs["prerequisites"].add(direction(pair, roster))
    for pair in rows(rules["overlap"]):
        a, b = direction(pair, roster)
        pairs["overlap"].update(((a, b), (b, a)))
    for row in rows(rules["witnesses"]):
        fields(row, "kind " + CLAIM_FIELDS)
        kind = row["kind"]
        require(kind in KINDS, "unknown rule")
        pair = direction(row["pair"], roster)
        pairs[kind].add(pair)
        # An unmapped witness still warns about a pair. It can never claim a repair.
        text(row["interface"])
        if row["role"] is not None or row["mechanism"] is not None:
            keys[kind].add(identity(row, roster))
    pairs["union"] = set().union(*(pairs[kind] for kind in KINDS))
    keys["union"] = set().union(*keys.values())
    return pairs, keys


def first_pairs(first, roster, base):
    require(first["stage"] == "first", "expected the first integration")
    tracks, candidate = first["tracks"], first["candidate"]
    if first["coverage"] == "unknown":
        require(tracks is None and candidate is None and first["pairs"] is None,
                "missing first evidence must be null")
        return None
    require(isinstance(tracks, dict) and tracks.keys() == roster, "track roster mismatch")
    hex_id(candidate, len(base))
    for tip in tracks.values():
        hex_id(tip, len(base))
    tips = set(tracks.values())
    require(len(tips) == len(roster) and base not in tips and candidate != base
            and (len(roster) > 1 or candidate in tips), "invalid first candidate or tracks")
    return {direction(pair, roster) for pair in rows(first["pairs"])}


def adjudicate(repairs, roster):
    require(repairs["stage"] == "repair", "expected repair evidence")
    verdicts, evidence = {}, set()
    disputed = 0
    if repairs["coverage"] == "unknown":
        require(repairs["events"] is None, "missing repair evidence must be null")
        return verdicts, disputed
    for event in rows(repairs["events"]):
        fields(event, CLAIM_FIELDS + " evidence verdict second")
        key = identity(event, roster)
        hex_id(event["evidence"])
        require(key not in verdicts and event["evidence"] not in evidence, "duplicate event")
        evidence.add(event["evidence"])
        verdict, second = event["verdict"], event["second"]
        if verdict == "disputed":
            disputed += 1
            require(second in (None, "verified", "unverified"), "invalid second ruling")
            verdict = second or verdict
        else:
            require(verdict in ("verified", "unverified") and second is None, "invalid ruling")
        verdicts[key] = verdict
    return verdicts, disputed


def vote(sets):
    """Each element of sets belongs to a different slot, including empty abstentions."""
    counts = Counter(item for group in sets for item in group)
    return {item for item, count in counts.items() if count >= 2}


def metric(predicted, actual, possible, complete, events):
    known = predicted is not None and actual is not None
    hits = len(predicted & actual) if known else None
    exact = known and complete
    return dict(pairs=sorted(predicted) if predicted is not None else None, possible=possible,
                hits=hits, extra=len(predicted - actual) if exact else None,
                misses=len(actual - predicted) if exact else None,
                precision=hits / len(predicted) if exact and predicted else None,
                recall=hits / len(actual) if exact and actual else None, events=events)


def score(value):
    """Evaluate one pinned attempt. Pair votes and event votes are independent."""
    fields(value, "packet calls rules first repairs pins")
    pins = value["pins"]
    fields(pins, "packet calls rules first repairs")
    roster = validate_packet(value["packet"], pins["packet"])
    snap = value["packet"]["snapshot"]
    rules = bound(value, pins, "rules", "prerequisites overlap witnesses")
    first = bound(value, pins, "first", "stage candidate tracks pairs")
    repairs = bound(value, pins, "repairs", "stage events")
    actual = first_pairs(first, roster, snap["binding"]["base"])
    pairs, keys = rule_sets(rules, roster)
    rule_methods = set(pairs)
    verdicts, disputed = adjudicate(repairs, roster)
    verified = {key for key, verdict in verdicts.items() if verdict == "verified"}
    events = {name: matches & verified for name, matches in keys.items()}
    calls, hashes = rows(value["calls"]), rows(pins["calls"])
    require(len(calls) == len(hashes) == len(SLOTS), "keep all three slots")
    statuses, ledger, call_pairs, call_events = [], [], [], {}
    for slot, call, expected in zip(SLOTS, calls, hashes):
        check_pin(call, expected)
        body = validate_call(call, pins["packet"], roster, slot)
        statuses.append(body["status"])
        name = f"call_{slot}"
        if body["status"] != "ok":
            pairs[name] = None
            continue
        guesses = [identity(row, roster) for row in body["risks"]]
        pairs[name] = {tuple(row["pair"]) for row in body["risks"] if row["pair"] is not None}
        call_pairs.append(pairs[name])
        call_events[name] = set(guesses) & verified
        for position, key in enumerate(guesses, 1):
            default = "unverified" if repairs["coverage"] == "complete" else "unknown"
            ledger.append(dict(call=slot, risk=position, verdict=verdicts.get(key, default)))

    calls_ok = len(call_pairs) == len(SLOTS)
    pairs["forecast_vote"] = vote(call_pairs) if calls_ok else None
    pairs["forecast_and_union"] = pairs["forecast_vote"] | pairs["union"] if calls_ok else None
    events["forecast_vote"] = vote(call_events.values())
    events["forecast_and_union"] = events["forecast_vote"] | events["union"]
    # Individual calls get statement credit even without corroboration.
    # Their event counts include only repairs another call also identified.
    for name, matches in call_events.items():
        events[name] = matches & events["forecast_vote"]
    possible = len(roster) * (len(roster) - 1)
    rules_ok = rules["coverage"] == "complete"
    first_ok = first["coverage"] == "complete"
    repairs_known = repairs["coverage"] != "unknown"
    repairs_ok = repairs["coverage"] == "complete" and "disputed" not in verdicts.values()
    methods = {}
    for name, predicted in pairs.items():
        # A first-candidate gap affects pair scoring only. Every forecast event
        # count, including a single call's credit, depends on the full vote.
        rules_available = rules_ok or (name not in rule_methods and name != "forecast_and_union")
        events_available = repairs_ok and rules_available and (calls_ok or name in rule_methods)
        count = len(events.get(name, ())) if events_available else None
        methods[name] = metric(predicted, actual, possible, first_ok and rules_available, count)
    return dict(source=snap["source"], eligible=len(roster) > 1 and snap["first_attempt"],
                complete=first_ok and rules_ok and calls_ok and repairs_ok,
                coverage={k: value[k]["coverage"] for k in ("rules", "first", "repairs")},
                statuses=statuses, methods=methods, ledger=ledger, disputed=disputed,
                statements=len(ledger),
                verified_statements=sum(r["verdict"] == "verified" for r in ledger) if repairs_known else None,
                rule_events=methods["union"]["events"], forecast_events=methods["forecast_vote"]["events"],
                incremental_events=len(events["forecast_vote"] - events["union"])
                if calls_ok and rules_ok and repairs_ok else None)


def decision(value):
    """Recompute from the registered packets. No reported total is trusted as input."""
    fields(value, "source packets waves privacy_breach budget_breach")
    require(value["source"] in ("synthetic", "live"))
    require(all(type(value[k]) is bool for k in ("privacy_breach", "budget_breach")))
    result = dict(source=value["source"], status="inconclusive", recommendation="unproven")
    if value["privacy_breach"] or value["budget_breach"]:
        return dict(result, status="stop", recommendation="stop")
    waves, packets = rows(value["waves"]), rows(value["packets"])
    require(len(waves) == len(packets), "packet register mismatch")
    identities, reports, issues = set(), [], set()
    if len(waves) != 10:
        issues.add("sample_size")
    for wave, expected in zip(waves, packets):
        report = score(wave)
        require(wave["pins"]["packet"] == expected and report["source"] == value["source"],
                "unexpected wave or sample source")
        snap = wave["packet"]["snapshot"]
        binding = snap["binding"]
        # Rebinding an attempt or changing the alias must not create another wave.
        # Keep the project check too, since a moved checkout changes the repository digest.
        slot = binding["phase"], binding["wave"]
        wave_ids = {("input", snap["input_id"]), ("repository", binding["repository"], slot),
                    ("project", snap["project"].casefold(), slot)}
        if not identities.isdisjoint(wave_ids):
            issues.add("repeat")
        identities.update(wave_ids)
        if len(binding["plans"]) == 1:
            issues.add("solo")
        if not snap["first_attempt"]:
            issues.add("restart")
        if not report["complete"]:
            issues.add("incomplete")
        reports.append(report)
    result["waves"] = len(waves)
    result["calls"] = Counter(status for r in reports for status in r["statuses"])
    if issues:
        return dict(result, issues=sorted(issues))
    totals = {key: sum(r[key] for r in reports)
              for key in ("rule_events", "incremental_events", "verified_statements", "statements")}
    possible = sum(r["methods"]["union"]["possible"] for r in reports)
    flagged = sum(len(r["methods"]["union"]["pairs"]) for r in reports)
    retain = 2 * flagged <= possible and totals["rule_events"] > 0
    consider = (totals["incremental_events"] >= 2 and totals["statements"] > 0
                and 3 * totals["verified_statements"] >= totals["statements"])
    if retain and consider and value["source"] == "live":
        result["recommendation"] = "seek_owner_review"
    return dict(result, **totals, status="measured", possible=possible, flagged=flagged,
                rules="retain" if retain else "revise", model="consider" if consider else "drop")


def main():
    commands = dict(packet=packet, seal=seal, score=score, decision=decision)
    if sys.argv[1:] in (["-h"], ["--help"]):
        print("usage: partition_forecast.py {packet,seal,score,decision} < input.json")
        print("Read one JSON object offline. See references/forecast.md for inputs and separate pins.")
        return 0
    try:
        require(len(sys.argv) == 2 and sys.argv[1] in commands, "choose packet, seal, score or decision")
        value = json.load(sys.stdin, object_pairs_hook=unique)
        result = commands[sys.argv[1]](value)
        print(json.dumps(result, sort_keys=True))
        return 0
    except (ValueError, RecursionError, OSError) as exc:
        message = str(exc) if isinstance(exc, Invalid) else "invalid JSON or stream"
        print("partition forecast: " + message, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
