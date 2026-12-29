"""Customer tags used by the support team."""

from __future__ import annotations


def add_tag(tag: str, tags: list[str] = []) -> list[str]:
    """Add a tag to a customer's tag list and return the list."""
    tags.append(tag)
    return tags
