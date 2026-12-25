from decimal import Decimal, ROUND_HALF_UP


def subtotal(items):
    """Sum quantity * unit_price for list of dicts with keys quantity, unit_price."""
    total = Decimal("0")
    for item in items:
        qty = Decimal(str(item["quantity"]))
        price = Decimal(str(item["unit_price"]))
        if qty < 0 or price < 0:
            raise ValueError("quantity and unit_price must be non-negative")
        total += qty * price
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
    """Support tax_exempt=True, non-negative validation, and Decimal ROUND_HALF_UP."""
    rate = Decimal(str(tax_rate))
    taxable = Decimal("0")
    exempt = Decimal("0")
    for item in items:
        qty = Decimal(str(item["quantity"]))
        price = Decimal(str(item["unit_price"]))
        if qty < 0 or price < 0:
            raise ValueError("quantity and unit_price must be non-negative")
        line = qty * price
        if item.get("tax_exempt", False):
            exempt += line
        else:
            taxable += line
    tax = taxable * rate
    return (taxable + tax + exempt).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
