---
name: modernize
description: Check an older PR against current main and determine whether its original fix still matters.
---

# Reassess an older pull request

Read the PR as a claim. Record the symptom, proposed behavior, head SHA and
base revision. Reproduce the issue on current main where practical. Trace
intervening changes to the same behavior, tests and dependencies.

Recommend keeping, revising, superseding or closing the proposal with evidence.
Only update a branch when authorized. Reproduce the intended behavior in an
isolated checkout, compare the new diff with the original, and run regression
checks. Recheck the remote head before publishing. Stop on concurrent edits.

[Upstream workflow](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/modernize)
