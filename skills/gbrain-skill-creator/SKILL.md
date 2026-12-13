---
name: gbrain-skill-creator
description: Author or evolve a GBrain skill and verify its triggers, privacy and registry entries before activation.
---

# GBrain skill authoring

Identify the skill pack, owner, target host and intended trigger. Check for
overlap before adding another entry. Work from a draft outside discovery.
Keep one capability per skill and include examples that should and should
not trigger it.

For this port, prepare the package under skills, register its source in the
GBrain map, and update the resolver when routing changes. Check metadata,
privacy, tests and a temporary installation. Verify the active name and path
in a fresh host after installation. Preserve any user edits detected since
the draft was created.

For a native CLI installation, inspect the available skills commands. Use
the draft or evolve workflow, check for the target harness, then activate
only within the requested scope. Keep the project manifest with the project.

[Upstream authoring workflow](https://github.com/garrytan/gbrain/tree/dc6d6dab2a7ccd97541ad1d6acbb9e7fb59795b5/skills/skill-creator)
