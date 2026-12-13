---
name: skill-autobench
description: Turn approved examples and regressions into repeatable skill comparisons.
---

# Build a repeatable skill evaluation

Use caller-supplied examples or synthetic equivalents. Access to a chat archive
or private transcript requires specific authorization. Remove unrelated data.
Choose representative successes, a prior failure and at least one case that
should leave state untouched. Hold back examples before editing the skill.

Freeze inputs, expected effects, grader and stop rule. Verify the grader with
a known failure, then compare with and without the skill at the same settings.
Report failures by case, including unintended actions and missing evidence.
Use eval-plan when a paid or larger comparison is requested.

[Upstream workflow](https://github.com/garrytan/gbrain/tree/dc6d6dab2a7ccd97541ad1d6acbb9e7fb59795b5/skills/skill-autobench)
