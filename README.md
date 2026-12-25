# AtmosBoost Engineering Blog

Notes from building small, reliable software for trucking and small business.

This repository collects short technical articles drawn from general
engineering practice: testing, monitoring, money calculations, and
designing software for people who work from a phone in a truck cab.
Each article stands on its own, uses only general knowledge, and ships
with small demonstration code where code helps.

Commercial product source code, internal configurations, and customer
data are not published here — and never will be.

## Articles

| # | Article | Topic |
|---|---------|-------|
| 001 | [Testing Python services without touching production](articles/001-testing-python-services.md) | Automated testing, stubbing external services, failure paths |
| 002 | [Monitoring a few Linux servers with small tools](articles/002-monitoring-linux-servers.md) | Health checks, alerting discipline, reading real load |
| 003 | [Money math that drivers can trust](articles/003-money-math-for-driver-pay.md) | Decimal arithmetic, rounding, expected vs. collected |
| 004 | [Designing apps for drivers, not for desks](articles/004-designing-apps-for-drivers.md) | Mobile-first UX for people who work on the road |

## Examples

Runnable demonstration code lives in [`examples/`](examples/):

- `money_math.py` — pay-share and settlement calculations using
  `decimal.Decimal`, as discussed in article 003.

Run the tests:

```bash
python -m pytest tests/ -q
python tools/validate_blog.py .
```

## About AtmosBoost

AtmosBoost is an ecosystem of products for trucking and small business.
Learn more at https://atmosboost.com

## License

Copyright © AtmosBoost LLC. All rights reserved. See [LICENSE](LICENSE).
The articles in this repository may be read and linked, but not
republished or reused without prior written permission.

## Security

To report a security issue, see [SECURITY.md](SECURITY.md).
