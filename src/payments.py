"""Look up a payment using a bounded HTTP request."""
import requests as client


def status(payment_id):
    response = client.get(f"https://payments.example.invalid/{payment_id}", timeout=3)
    response.raise_for_status()
    return response.json()["status"]
