---
title: "Autosave scheduling with dirty revisions"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Autosave scheduling with dirty revisions

## SMASH production guidance

Autosave should protect recent progress without turning every small gameplay event into a cloud write. Maintain a dirty revision when authoritative profile state changes, and let one writer capture a coherent revision for persistence. If another mutation occurs while the save is in flight, the profile remains dirty for the next save instead of incorrectly appearing fully saved.

Stagger scheduled work across profiles so round rewards do not synchronize all writes into a burst. Consider urgency separately: a durable purchase receipt may justify an immediate write, while repeated cosmetic equipment previews may not. Coalesce compatible state updates, but do not discard operations whose order has economic meaning.

A failure is clearing the dirty flag after a successful save even though that save represented an older revision. Another is allowing a retry of an old snapshot to overwrite newer state. Serialize writes per profile and make the committed revision visible to shutdown and UI logic. Never let a retry silently adopt a different operation identity.

Validate mutations just before capture, during the service call and immediately after completion. Inject one failed save and a delayed retry, then check the final stored revision and balance. Measure write frequency and maximum unsaved age under realistic round cadence. The historical autosave interval is evidence of an earlier design, not a fresh performance or durability guarantee.

Basis: Periodic saves and ordered retries support player-data systems. [Player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Request budgets and service backpressure](Request%20budgets%20and%20service%20backpressure.md), [Shutdown draining and the limits of final saves](Shutdown%20draining%20and%20the%20limits%20of%20final%20saves.md), [Session leases and stale-writer fencing](Session%20leases%20and%20stale-writer%20fencing.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
