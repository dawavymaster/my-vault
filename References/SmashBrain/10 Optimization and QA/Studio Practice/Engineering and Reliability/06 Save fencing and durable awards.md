---
title: "Save fencing and durable awards"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Save fencing and durable awards

## Evidence and scope

Roblox's **Implement player data and purchasing systems** explains per-key request ordering, session locking, and recording a purchase before acknowledging completion. It explicitly labels its sample implementation as reference code requiring extensive testing. [Official documentation](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing).

Review mode: retries, session-locking, receipt-processing, and player-data sections read. No store, purchase, receipt, or saved player record was touched. This note is original engineering guidance for reviewing the existing system rather than installing a replacement.

## Original SMASH adaptation: model the right to write

A save is not simply a table and a retry loop. The writer must still be entitled to update that player's current session. Represent profile status explicitly: loading, active, read-only fallback, releasing, or closed. Associate active status with an ownership token and the loaded schema version. Keep a clear distinction between data displayed for temporary play and data authorized for durable storage.

When an earlier server resumes after a delay, it must not overwrite a newer session. Review ownership at the actual update boundary, not only when loading. A missing lock is not automatically evidence that an old writer is allowed to save: another session may have acquired and released ownership in the meantime. This is the failure that a fencing-style identity check is intended to prevent. The exact strategy must be evaluated against the deployed datastore wrapper before changing it.

Do not let a fallback profile silently become a valid source of truth. If loading fails, any temporary default state must carry an unsaveable status. UI messaging and purchase availability should follow that status. Hiding the error may preserve a clean screen for a moment but can create an irreversible-looking loss when defaults later overwrite real progression.

## Concrete scenario: one reward, three delivery attempts

Suppose a match reward is submitted, the storage operation may have succeeded, and the response is lost. The caller cannot safely infer failure from the missing response. Retrying the same durable operation identity should converge to one award, while a genuinely different match reward remains eligible. Define the deduplication scope and retention policy rather than using one global “already rewarded” boolean.

Keep the durable award and its processed identity in a consistency boundary that the existing storage approach can enforce. A visual celebration can be retried or suppressed separately; it must not be the source of truth for currency. A developer-product receipt has platform-specific semantics and must use the supported server callback. Do not generalize a cosmetic button's success animation into purchase proof.

When migrating schemas, preserve the ability to identify old and new fields. A rollback plan needs to consider data already written by the new version. Rolling code back while leaving an incompatible profile format can make recovery worse. Prefer additive, versioned transitions where feasible, and create an isolated migration fixture from representative synthetic records. Never test a migration against live player data merely to see whether it works.

## Failure signatures

Progress reverts after a fast rejoin: investigate stale session writes. Duplicate rewards after a retry: investigate missing durable operation identity. Data loss after a loading error: investigate saveable defaults. Failures clustered on shutdown: investigate queue depth and finalization deadlines. A migration that passes only on new profiles: investigate old-schema fixtures and absent fields.

## Acceptance checks and efficient prompting

Use a fake storage adapter with controlled outcomes: success, failure before commitment, unknown outcome after commitment, ownership change, and delayed response. Verify both safety and liveness: no unauthorized overwrite or duplicate award, and a valid new session can eventually proceed according to the chosen policy. Record which guarantees the fake adapter models and which real platform behaviors remain untested.

Ask Claude: “Show the profile state machine, durable operation identity, and behavior after an ambiguous write result. Include a fast-rejoin timeline and a rollback compatibility table. Reuse the current persistence system unless a demonstrated defect requires a focused change.” The goal is evidence that player trust survives interruption, not a larger collection of generic retry helpers.

Related: [Causal journals](02%20First%20divergence%20and%20causal%20journals.md) · [Security](07%20Remote%20validation%20and%20bounded%20evidence.md) · [Review gates](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
