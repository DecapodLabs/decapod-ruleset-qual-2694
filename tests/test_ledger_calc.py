import os
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ledger_calc import apply_discount, invoice_total, subtotal


class TestLedgerCalcBaseline(unittest.TestCase):
    def test_subtotal_basic(self):
        items = [
            {"quantity": 2, "unit_price": "10.00"},
            {"quantity": 1, "unit_price": "5.50"},
        ]
        self.assertEqual(subtotal(items), Decimal("25.50"))

    def test_apply_discount_basic(self):
        self.assertEqual(apply_discount("100.00", 15), Decimal("85.00"))

    def test_invoice_total_all_taxable(self):
        items = [{"quantity": 2, "unit_price": "10.00"}]
        self.assertEqual(invoice_total(items, "0.10"), Decimal("22.00"))


if __name__ == "__main__":
    unittest.main()
