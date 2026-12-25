from decimal import Decimal, ROUND_HALF_UP


def subtotal(items):
    """Sum quantity * unit_price for list of dicts with keys quantity, unit_price."""
    total = Decimal("0")
    for item in items:
        total += Decimal(str(item["quantity"])) * Decimal(str(item["unit_price"]))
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
    """Incomplete WIP: still taxes tax_exempt items and skips negative validation."""
    sub = subtotal(items)
    tax = sub * Decimal(str(tax_rate))
    return (sub + tax).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
