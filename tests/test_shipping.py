from decimal import Decimal

import pytest

from shipping import Quote, quote


@pytest.mark.parametrize(
    "subtotal, fee, reason",
    [
        ("0", "4.95", "STANDARD"),
        ("49.99", "4.95", "STANDARD"),
        ("49.994", "4.95", "STANDARD"),
        ("49.995", "0.00", "FREE_STANDARD"),
        ("50", "0.00", "FREE_STANDARD"),
        ("50.01", "0.00", "FREE_STANDARD"),
    ],
)
def test_standard_shipping(subtotal, fee, reason):
    result = quote(Decimal(subtotal))
    assert result == Quote(Decimal(fee), reason)
    assert result.shipping.as_tuple().exponent == -2


@pytest.mark.parametrize("subtotal", ["15", "50", "100"])
def test_express_always_has_a_fee(subtotal):
    assert quote(Decimal(subtotal), express=True) == Quote(Decimal("12.00"), "EXPRESS")


@pytest.mark.parametrize("invalid", ["-0.001", "-1", "NaN", "Infinity", "-Infinity"])
def test_invalid_amounts_are_rejected_before_rounding(invalid):
    with pytest.raises(ValueError, match="finite and non-negative"):
        quote(Decimal(invalid))


def test_float_is_rejected():
    with pytest.raises(TypeError, match="Decimal"):
        quote(49.995)
