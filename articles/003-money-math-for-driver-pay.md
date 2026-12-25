---
title: Money math that drivers can trust
date: 2026-12-25
topic: calculations
---

# Money math that drivers can trust

A driver checking a weekly settlement does the arithmetic on a phone
calculator. If the app disagrees by a cent, the app is wrong — even
when the cent came from a floating-point artifact the developer finds
perfectly reasonable. Money code has one job: agree with the
calculator, every time.

## Never let binary floats touch money

`0.1 + 0.2 != 0.3` in binary floating point. That is fine for physics
and fatal for pay. Use decimal arithmetic end to end, and quantise to
cents at every boundary a human can see:

```python
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")

def share_of(gross: Decimal, percent: Decimal) -> Decimal:
    return (gross * percent / Decimal("100")).quantize(
        CENT, rounding=ROUND_HALF_UP
    )
```

`ROUND_HALF_UP` is the rule people expect from school arithmetic:
half a cent rounds up. Banker's rounding is defensible in a bank;
in a pay app it reads as a mistake.

## Keep three numbers, not one

A settlement is a story, not a total:

- **Expected** — what the agreed percentage says should be paid.
- **Collected** — what actually arrived.
- **To be paid** — Expected − Collected.

Showing all three turns "the app is wrong" into a checkable line:
either a load is missing, a percentage is wrong, or a payment has not
landed yet. Each cause has a different fix, and the driver can point
at the exact one.

## Percentages are per agreement, not global

Different loads can carry different percentages — a partial load, a
special arrangement, an older agreement for older loads. Store the
percentage *on the record it applies to* and never recalculate a past
week with today's settings. History that changes silently destroys
trust faster than any bug.

The runnable version of these rules is in
[`examples/money_math.py`](../examples/money_math.py), with tests in
[`tests/`](../tests/).
