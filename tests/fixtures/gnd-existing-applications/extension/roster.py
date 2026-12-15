"""Fixture implementation of the one-person shift membership service."""
import json


class MissingSource(ValueError):
    pass


def _envelope(pairs):
    if len(pairs) != 1 or pairs[0][0] != "members":
        raise ValueError("Expected an array of person names")
    return dict(pairs)


def fixture_provider(path):
    def contains(*, person):
        if path is None:
            raise MissingSource("No shift roster supplied")
        members = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_envelope)
        if isinstance(members, dict):
            members = members["members"]
        if not isinstance(members, list) or any(type(name) is not str for name in members):
            raise ValueError("Expected an array of person names")
        return person in members
    return contains
