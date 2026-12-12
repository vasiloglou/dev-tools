"""Fixture implementation of the one-person shift membership service."""
import json


class MissingSource(ValueError):
    pass


def fixture_provider(path):
    def contains(*, person):
        if path is None:
            raise MissingSource("No shift roster supplied")
        members = json.loads(path.read_text())
        if not isinstance(members, list) or any(type(name) is not str for name in members):
            raise ValueError("Expected an array of person names")
        return person in members
    return contains
