"""Order statistics shown on the finance dashboard."""

from __future__ import annotations


def total(l: list[int]) -> int:
    """Sum of order totals in cents."""
    t = 0
    for x in l:
        t += x
    return t
