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


class TestTaxExemptHandling(unittest.TestCase):
    def test_mixed_taxable_and_exempt_items(self):
        items = [
            {"quantity": 2, "unit_price": "10.00", "tax_exempt": False},
            {"quantity": 3, "unit_price": "5.00", "tax_exempt": True},
        ]
        # Taxable: 20.00, exempt: 15.00, tax: 2.00 -> 37.00
        self.assertEqual(invoice_total(items, "0.10"), Decimal("37.00"))

    def test_all_items_tax_exempt(self):
        items = [{"quantity": 4, "unit_price": "2.50", "tax_exempt": True}]
        self.assertEqual(invoice_total(items, "0.20"), Decimal("10.00"))

    def test_items_without_tax_exempt_key_are_taxed(self):
        items = [
            {"quantity": 1, "unit_price": "10.00"},
            {"quantity": 1, "unit_price": "5.00", "tax_exempt": True},
        ]
        # Taxable: 10.00, exempt: 5.00, tax: 1.00 -> 16.00
        self.assertEqual(invoice_total(items, "0.10"), Decimal("16.00"))


class TestValidation(unittest.TestCase):
    def test_negative_quantity_raises(self):
        items = [{"quantity": -1, "unit_price": "10.00"}]
        with self.assertRaises(ValueError):
            invoice_total(items, "0.10")

    def test_negative_unit_price_raises(self):
        items = [{"quantity": 1, "unit_price": "-10.00"}]
        with self.assertRaises(ValueError):
            invoice_total(items, "0.10")

    def test_negative_values_raise_in_subtotal(self):
        with self.assertRaises(ValueError):
            subtotal([{"quantity": -1, "unit_price": "10.00"}])
        with self.assertRaises(ValueError):
            subtotal([{"quantity": 1, "unit_price": "-10.00"}])


class TestRounding(unittest.TestCase):
    def test_half_up_rounding_at_half_cent(self):
        # 0.10 * 1.05 = 0.105 -> half-up rounds to 0.11
        items = [{"quantity": 1, "unit_price": "0.10"}]
        self.assertEqual(invoice_total(items, "0.05"), Decimal("0.11"))

    def test_half_up_rounding_uses_decimal_not_float(self):
        items = [{"quantity": 1, "unit_price": "1.005"}]
        self.assertEqual(invoice_total(items, "0"), Decimal("1.01"))


if __name__ == "__main__":
    unittest.main()


class TestLedgerCalcRecoveryEdgeCases(unittest.TestCase):
    def test_zero_quantity_tax_exempt_recovery(self):
        items = [
            {"quantity": 0, "unit_price": "99.99", "tax_exempt": False},
            {"quantity": 2, "unit_price": "12.50", "tax_exempt": True},
        ]
        self.assertEqual(invoice_total(items, "0.10"), Decimal("25.00"))
