"""Two fictional checkout subjects. Inputs carry histories, never oracle labels."""


def number(value):
    if type(value) is int or (isinstance(value, str) and value.isascii() and value.isdecimal()
                              and str(int(value)) == value):
        return int(value)
    raise ValueError("invalid identifier")


def checkout(payload: dict, *, ignore_branch: bool = False) -> str:
    desk, member = number(payload["desk"]), number(payload["local"])
    instant = payload["checkout"]
    missing = False
    if "held" in payload:
        locations = {number(row["branch"]) for row in payload["held"]
                     if number(row["copy"]) == number(payload["copy"])}
        if len(locations) != 1:
            missing = True
        elif desk not in locations:
            return "deny"
    if "loan" in payload:
        loan = payload["loan"]
        if loan is None:
            missing = True
        elif number(loan["copy"]) == number(payload["copy"]) and loan["end"] > instant:
            return "deny"
    if payload["events"] is None:
        return "unknown"
    active = set()
    for action, branch, local, tick in sorted(payload["events"], key=lambda row: row[3]):
        if action != "grant":
            raise ValueError("unexpected event")
        key = number(branch), number(local)
        if tick <= instant:
            active.add(key)
    found = any(local == member for _, local in active) if ignore_branch else (desk, member) in active
    if not found:
        return "deny"
    return "unknown" if missing else "allow"


def faulty_checkout(payload: dict, *, fault: str) -> str:
    """Change one behavior at a time, without access to the control table."""
    if fault == "always-allow":
        return "allow"
    if fault == "always-deny":
        return "deny"
    if fault == "ignore-branch":
        return checkout(payload, ignore_branch=True)
    if fault == "read-future":
        grants = payload["events"]
        if grants is not None:
            grants = [[op, desk, local, min(tick, payload["checkout"])] for op, desk, local, tick in grants]
        return checkout(dict(payload, events=grants))
    if fault == "ignore-availability":
        return checkout({key: value for key, value in payload.items() if key != "loan"})
    if fault == "literal-patron":
        return checkout(payload) if number(payload["local"]) == 7 else "deny"
    if fault == "unknown-as-deny":
        decision = checkout(payload)
        return "deny" if decision == "unknown" else decision
    raise ValueError("unknown checkout fault")
