from decimal import Decimal
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from src.cart import subtotal, apply_discount, with_tax, total


def test_subtotal_adds_every_line():
    assert subtotal([(10, 2), (5, 3)]) == Decimal("35")


def test_discount_takes_a_percentage_off():
    assert apply_discount(Decimal("100"), 10) == Decimal("90")


def test_tax_is_added_on_top():
    assert with_tax(Decimal("100"), 8) == Decimal("108")
