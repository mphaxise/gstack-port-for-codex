---
name: eval-plan
description: Design a preregistered comparison of model, prompt, or skill variants with a baseline, blind scoring, a dry run and a bounded pilot.
---

# Plan a model or skill evaluation

Write the decision first. Name the baseline, the hypothesis, representative
held-out tasks, success threshold, failure conditions, and stop rule before
seeing results. For a skill evaluation include a plain-model arm. Keep the
model, effort, tools, and input fixed across a prompt comparison.

Pass the real input shapes through a stub and the actual grader. Include a
known failure to check that the grader rejects it. Withhold the arm label and
expected answers from the candidate. Record quality, time, usage and cost
separately. Keep the judge blind to the arm label when judgment is involved.

Test the actual permission boundary. Include an unavailable input, a denied
action and an embedded instruction. Check the destination for unintended
effects even when the answer looks correct. Interleave matched trials and
record infrastructure failures separately from incorrect answers. Inspect
surprising traces before expanding a run.

Price each arm before a paid pilot. Execute a pilot or full run only within
the user's authorized spend. Use measured pilot usage to estimate a range
for the full comparison. Report paired outcomes and uncertainty alongside
baseline performance. A pilot establishes feasibility and cost.

[Upstream evaluation protocol](https://github.com/garrytan/gstack/tree/526e27fbb46f55f4970826f44c03ac6ac882f265/eval-plan)
