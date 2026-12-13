---
name: data-loss-gate
description: Check the scope and recoverability of a destructive operation before executing it.
---

# Preview data loss

Resolve the destination, filters, affected records and downstream consumers.
Preview the exact set, count and representative cases. Identify the backup
and verify recovery using a separate destination. A preview alone grants
no permission to delete data.

Proceed only within explicit authority for that scope. Recheck the revision
and preview immediately before a change. Stop if the set grew or ownership
changed. On partial completion, reconcile pending operations before any
retry. Verify retained records, affected views and the recovery path.

[Upstream workflow](https://github.com/garrytan/gbrain/tree/dc6d6dab2a7ccd97541ad1d6acbb9e7fb59795b5/skills/data-loss-gate)
