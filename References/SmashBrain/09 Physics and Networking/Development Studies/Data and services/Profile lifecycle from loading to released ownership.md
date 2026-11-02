---
title: "Profile lifecycle from loading to released ownership"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Profile lifecycle from loading to released ownership

## SMASH production guidance

A profile should have a lifecycle that other services can query without guessing from a table's existence. Useful proposed states include loading, writable, read-only fallback, releasing and ownership lost. The economy, quests and equipment services should accept consequential mutations only while the profile is writable and its ownership token is current.

Keep the loaded profile behind one mutation interface. UI replication can expose Credits and owned items, while internal lease tokens, retry state and receipt history remain server-side. Do not let a hero-selection module directly save a copied profile because it happens to need an equipped skin. Central ownership prevents independently correct features from overwriting one another.

A failure occurs when a player leaves during loading and the completion callback creates an active profile after cleanup has already run. Another is marking a profile ready before migrations and structural validation finish. Carry a player-session generation through the entire load path and publish readiness only after all required checks succeed.

Validate join, leave during load, failed load, ownership loss and rapid rejoin in an isolated data environment. Inspect which services can mutate each state and whether stale callbacks are discarded. The existing vault describes a lease and Studio-specific stores; compare those claims with current source before relying on them. This research did not access or modify player data.

Basis: Player-data systems need explicit load and ownership handling. [Player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Session leases and stale-writer fencing](Session%20leases%20and%20stale-writer%20fencing.md), [Failed loads must not become writable defaults](Failed%20loads%20must%20not%20become%20writable%20defaults.md), [Schema migrations that preserve old ownership](Schema%20migrations%20that%20preserve%20old%20ownership.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
