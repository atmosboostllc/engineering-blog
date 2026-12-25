---
title: Testing Python services without touching production
date: 2026-12-25
topic: testing
---

# Testing Python services without touching production

The most expensive test is the one that quietly talks to a real service:
it burns a real quota, sends a real email, or changes real data — and
then passes, so nobody notices until the bill or the angry customer
arrives. We learned to treat "tests never touch production" as a rule
with mechanics behind it, not as a hope.

## Make the outside world a parameter

Code that creates its own HTTP client, mail sender, or database
connection deep inside a function cannot be tested without that service.
Pass the dependency in instead:

```python
def send_receipt(mailer, address, total):
    mailer.send(address, subject="Receipt", body=f"Total: {total}")
```

In production the caller passes the real mailer. In tests it passes a
fake that records what it was asked to send. No network, no quota, and
the test can assert on the exact message.

## Stub at the boundary, not everywhere

- Replace external services (mail, payments, third-party APIs) with
  small in-memory fakes that implement the same interface.
- Keep the fake honest: if the real API can fail with a timeout or a
  rejection, the fake needs a switch to fail the same way.
- Test the failure paths on purpose. A happy-path-only suite proves the
  demo works; the failure paths are where users actually lose data.

## Keep test data obviously synthetic

Names like `driver-test-001` and amounts like `100.00` make it
impossible to mistake a fixture for a real record when something does
leak into a log or a screenshot. Never copy a production row into a
test, even "anonymised" — anonymisation fails in creative ways.

## A short checklist

1. Can the whole suite run with the network cable pulled? It should.
2. Does any test read a real credential or a real address? It must not.
3. Is there at least one test per external service that simulates its
   failure?
4. Do the tests assert on outcomes a user would notice, not only on
   internal calls?

A suite that passes offline, quickly, and covers the failure paths is
worth more than a large suite that needs the real world to run.
