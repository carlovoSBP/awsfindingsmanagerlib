"""Smoke tests for awsfindingsmanagerlib."""

from awsfindingsmanagerlib import hello


def test_sanity() -> None:
    """Sanity check."""
    assert True


def test_integration() -> None:
    """Integration test for hello function."""
    assert hello() == "Hello you from awsfindingsmanagerlib!"
