import unittest
from unittest.mock import patch
from src import payments


class PaymentTest(unittest.TestCase):
    @patch("src.payments.client.get")
    def test_status(self, get):
        get.return_value.json.return_value = {"status": "settled"}
        self.assertEqual(payments.status(42), "settled")
        get.assert_called_once_with("https://payments.example.invalid/42", timeout=3)
        get.return_value.raise_for_status.assert_called_once()

