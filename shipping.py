"""calculate a shipping quote in USD for one parcel."""

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True)
class Quote:
    shipping: Decimal
    reason: str


def quote(subtotal: Decimal, *, express: bool = False) -> Quote:
    """Apply the free-shipping threshold after rounding the subtotal to cents."""
    if not isinstance(subtotal, Decimal):
        raise TypeError("subtotal must be a Decimal")
    if not subtotal.is_finite() or subtotal < 0:
        raise ValueError("subtotal must be finite and non-negative")

    total = subtotal.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if express:
        return Quote(Decimal("12.00"), "EXPRESS")
    if total >= Decimal("50.00"):
        return Quote(Decimal("0.00"), "FREE_STANDARD")
    return Quote(Decimal("4.95"), "STANDARD")
