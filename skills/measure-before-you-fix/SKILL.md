---
name: measure-before-you-fix
description: Diagnose stale data, a slow step or a timeout with direct measurements before changing the system.
---

# Measure a suspected delay

Record the expected schedule, timezone and threshold. Compare source event
time, successful processing time and observed delivery time. Time a bounded
read or replay with a monotonic clock. Check the result and exit status.

Distinguish queue delay, a stopped producer, a slow operation, and an alert
using the wrong threshold. State which observation would disprove the
diagnosis. After an authorized fix repeat the same measurement, then inspect
the next real result and report the remaining gap.

[Upstream workflow](https://github.com/garrytan/gbrain/tree/dc6d6dab2a7ccd97541ad1d6acbb9e7fb59795b5/skills/measure-before-you-fix)
