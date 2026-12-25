import sys
from decimal import Decimal
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "examples"))

from money_math import expected_total, share_of, to_be_paid


def test_share_basic():
    assert share_of(Decimal("1000.00"), Decimal("33")) == Decimal("330.00")


def test_share_rounds_half_up():
    # 10.005 -> 10.01 under ROUND_HALF_UP (not banker's rounding)
    assert share_of(Decimal("100.05"), Decimal("10")) == Decimal("10.01")


def test_share_zero_and_full():
    assert share_of(Decimal("500.00"), Decimal("0")) == Decimal("0.00")
    assert share_of(Decimal("500.00"), Decimal("100")) == Decimal("500.00")


def test_share_rejects_bad_input():
    with pytest.raises(ValueError):
        share_of(Decimal("-1.00"), Decimal("10"))
    with pytest.raises(ValueError):
        share_of(Decimal("100.00"), Decimal("101"))


def test_expected_total_mixed_percents():
    loads = [
        (Decimal("1000.00"), Decimal("33")),
        (Decimal("500.00"), Decimal("30")),
    ]
    assert expected_total(loads) == Decimal("480.00")


def test_to_be_paid():
    assert to_be_paid(Decimal("480.00"), Decimal("300.00")) == Decimal("180.00")
    assert to_be_paid(Decimal("480.00"), Decimal("480.00")) == Decimal("0.00")
