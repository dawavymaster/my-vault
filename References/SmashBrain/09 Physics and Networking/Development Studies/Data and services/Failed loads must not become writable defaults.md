---
title: "Failed loads must not become writable defaults"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Failed loads must not become writable defaults

## SMASH production guidance

A missing profile and an unreadable profile are different outcomes. A successful read that finds no record can initialize a new account. A service error, invalid record or ownership conflict must not be interpreted as an empty account that can later overwrite real progress. Represent the reason explicitly and keep fallback state non-writable.

Choose a player experience for degraded access that respects existing systems. The player might view limited content or wait with a clear message, but purchases, pack consumption and persistent rewards need a defined policy while data is unavailable. Do not promise progress will save unless the system has a durable way to reconcile it. Keep the existing menu visual language while making the state understandable.

A failure is a generic `value or defaults` expression after a protected call. It hides whether the call failed, returned no record, or returned malformed data. Another is retrying later and merging a temporary balance into the real profile without a transaction ledger, enabling duplication.

Validate true first join, transient error, malformed data, active lease conflict and unsupported future schema separately. Confirm no save path accepts fallback data, including leave-save and shutdown handlers. Then test recovery when a later load succeeds: the authoritative profile replaces the temporary view through a deliberate transition, with no accidental rewards carried across.

Basis: Failed-load defaults must not overwrite durable player data. [Player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md), [Error boundaries that preserve useful failure information](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Error%20boundaries%20that%20preserve%20useful%20failure%20information.md), [Shutdown draining and the limits of final saves](Shutdown%20draining%20and%20the%20limits%20of%20final%20saves.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
