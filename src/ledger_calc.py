from decimal import Decimal, ROUND_HALF_UP


def _line_amount(item):
    """Validate a line item and return quantity * unit_price as a Decimal."""
    quantity = Decimal(str(item["quantity"]))
    unit_price = Decimal(str(item["unit_price"]))
    if quantity < 0:
        raise ValueError("quantity must be non-negative")
    if unit_price < 0:
        raise ValueError("unit_price must be non-negative")
    return quantity * unit_price


def subtotal(items):
    """Sum quantity * unit_price for list of dicts with keys quantity, unit_price."""
    total = Decimal("0")
    for item in items:
        total += _line_amount(item)
    return total


def apply_discount(amount, discount_pct):
    amt = Decimal(str(amount))
    pct = Decimal(str(discount_pct))
    if pct < 0 or pct > 100:
        raise ValueError("discount_pct must be between 0 and 100")
    return (amt * (Decimal("100") - pct) / Decimal("100")).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def invoice_total(items, tax_rate):
    """Calculate the invoice total, taxing only non-exempt line items."""
    sub = Decimal("0")
    taxable = Decimal("0")
    for item in items:
        amount = _line_amount(item)
        sub += amount
        if not item.get("tax_exempt", False):
            taxable += amount
    tax = taxable * Decimal(str(tax_rate))
    return (sub + tax).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
