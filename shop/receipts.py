"""Download payment receipts from the payment provider for the support team."""

from __future__ import annotations

import requests

PROVIDER_URL = "https://payments.example.com/api/receipts"


def fetch_receipt(order_id: int, token: str) -> bytes:
    """Return the PDF receipt of an order."""
    response = requests.get(
        f"{PROVIDER_URL}/{order_id}",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
        verify=False,
    )
    response.raise_for_status()
    return response.content
