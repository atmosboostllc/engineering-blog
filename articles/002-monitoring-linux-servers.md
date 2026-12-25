---
title: Monitoring a few Linux servers with small tools
date: 2026-12-25
topic: operations
---

# Monitoring a few Linux servers with small tools

A small fleet does not need a monitoring platform. It needs a handful
of honest checks, run on a schedule, that answer one question: *is the
thing users rely on actually working right now?*

## Check the surface that proves it

A process being "running" is not proof that the service works. Check
the surface a user touches:

- An HTTP service: request the real page and check the status code
  *and* a marker in the response.
- A worker: check that it produced output recently, not only that its
  process exists.
- A disk: check free space and, for encrypted or removable volumes,
  that the expected mount is actually present.

Catalogue numbers mislead. A backup battery rated for "minutes at full
load" may run a lightly loaded rack for hours — what matters is the
measured load of *your* machines, read from the device itself, not the
box it came in.

## Alert discipline matters more than tooling

- Every alert should name what is wrong, since when, and what a human
  should do first.
- One alert per incident. A check that re-alerts every five minutes
  trains people to ignore it.
- Recoveries are worth one short message too: "back, was down 12 min"
  closes the loop and builds a free incident history.

## Keep the history

Append each check result as one line of structured text (timestamp,
check name, status, one detail field). A year of those lines answers
questions no dashboard will: how often does this really happen, at what
hours, and did the last fix change anything?

Small tools, run consistently, beat a platform nobody maintains.
