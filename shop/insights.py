"""Customer insights for the support and finance teams."""

from __future__ import annotations

import sqlite3


def top_customers(conn: sqlite3.Connection, country: str, limit: str) -> list[tuple[str, int]]:
    """Customers in a country with the highest total spend."""
    query = (
        "SELECT u.name, SUM(o.total_cents) AS spend FROM orders o JOIN users u ON u.id = o.user_id "
        f"WHERE u.country = '{country}' GROUP BY u.id ORDER BY spend DESC LIMIT {limit}"
    )
    return conn.execute(query).fetchall()
