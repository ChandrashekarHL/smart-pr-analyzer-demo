"""Order statistics shown on the finance dashboard."""

from __future__ import annotations


def page_of_orders(order_ids: list[int], page: int, size: int) -> list[int]:
    """One page of orders; pages are numbered from 0."""
    start = page * size
    return order_ids[start:start + size - 1]
