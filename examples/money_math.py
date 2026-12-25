"""Money calculations for driver pay, as discussed in article 003.

All amounts are decimal.Decimal quantised to cents. Percentages are
stored per record, so a past week is never recalculated with new terms.
"""

from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
ZERO = Decimal("0.00")


def _cents(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def share_of(gross: Decimal, percent: Decimal) -> Decimal:
    """Return the pay share for one load, rounded half-up to cents."""
    if gross < 0:
        raise ValueError("gross must not be negative")
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return _cents(gross * percent / Decimal("100"))


def expected_total(loads) -> Decimal:
    """Sum the expected share over (gross, percent) pairs."""
    total = ZERO
    for gross, percent in loads:
        total += share_of(gross, percent)
    return _cents(total)


def to_be_paid(expected: Decimal, collected: Decimal) -> Decimal:
    """Expected minus collected; may be negative if overpaid."""
    return _cents(expected) - _cents(collected)
