"""Cart pricing: line items, an optional percentage discount, then sales tax."""

from decimal import Decimal


def line_total(unit_price, quantity):
    """The cost of one line before any discount."""
    return Decimal(str(unit_price)) * quantity


def subtotal(items):
    """Every line added up, before discount and tax."""
    return sum((line_total(price, qty) for price, qty in items), Decimal("0"))


def apply_discount(amount, percent_off):
    """Take `percent_off` percent off `amount`."""
    return amount - (amount * Decimal(str(percent_off)) / 100)


def with_tax(amount, tax_rate):
    """Add sales tax at `tax_rate` percent."""
    return amount + (amount * Decimal(str(tax_rate)) / 100)


def total(items, percent_off=0, tax_rate=0):
    """The customer-facing total: subtotal, then discount, then tax.

    Tax is charged on the DISCOUNTED amount — a customer does not pay tax on a
    price they were never charged.
    """
    return with_tax(apply_discount(subtotal(items), percent_off), tax_rate)
