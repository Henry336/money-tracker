import os

import httpx

API_BASE_URL = os.environ["API_BASE_URL"]


async def create_expense(
    name: str,
    amount: str,
    spent_at: str,
    payment_method: str = "bank",
    notes: str | None = None,
):
    async with httpx.AsyncClient(base_url=API_BASE_URL) as client:
        response = await client.post(
            "/expenses",
            json={
                "name": name,
                "amount": amount,
                "spent_at": spent_at,
                "payment_method": payment_method,
                "notes": notes,
            },
        )

        response.raise_for_status()  # raises an exception if not 2xx code

        return response.json()
