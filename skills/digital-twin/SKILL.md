---
name: digital-twin
description: Exercise an integration end to end against a contract-checked local service fake. Use for offline API, queue, webhook and worker tests.
---

# Local service tests

Identify the real client entry point, the documented service contract, and
the observable effect. Reuse an existing local emulator when practical.
Use synthetic data and isolated loopback endpoints. Block accidental live
network calls. Fail the test if an unexpected service receives a request.

Check the fake against a versioned schema or approved sanitized fixtures.
Exercise success, rejected input, timeout after acceptance, and replay.
Assert the result at the boundary, including call counts, duplicate suppression
and persistence after retry. Include a negative control that would catch a
wrong response or an unintended effect.

Report the tested revision, services, scenarios, assertions and failures.
When the upstream receipt tool is installed, verify its receipt for that
revision and confirm every claimed service is present. Distinguish a local
contract test from a separately authorized live integration check.

[Upstream integration criteria](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/digital-twin)
