---
title: "Cross-server messages as refresh hints"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cross-server messages as refresh hints

## SMASH production guidance

A cross-server notification is useful for telling other servers that something changed, but important state should remain recoverable from an authoritative store. Publish a small invalidation containing the entity, revision and category, then let receivers refresh or compare their cached version. Avoid sending an entire mutable profile through a global topic.

For SMASH, a revised shop rotation or administrative configuration could notify servers to re-read an approved version. A receiver that missed the message should still discover the new version through bounded periodic checking or on-demand validation. Separate topic naming by environment so a test notification cannot affect production behavior.

A failure occurs when a message is treated as the only proof that a reward exists. A server starting afterward has no way to reconstruct it. Another is processing old notifications after a newer configuration is already active, rolling the cache backward. Revision comparison and idempotent handlers make repeated or delayed refreshes harmless.

Validate duplicate, delayed and missing notifications, plus a server that subscribes after the change. Inspect whether caches eventually converge and whether service failure leaves a coherent last-known state. Do not create a remote-controlled arbitrary command channel; every message category needs a narrow schema and trusted publisher path. No cross-server topic was created or published during this research.

Basis: MessagingService supports named topics and subscriptions. [Cross-server messaging](https://create.roblox.com/docs/cloud-services/cross-server-messaging). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Memory-store queues for temporary coordination](Memory-store%20queues%20for%20temporary%20coordination.md), [Daily shop rotation with a versioned catalogue](Daily%20shop%20rotation%20with%20a%20versioned%20catalogue.md), [Leaderboards as rebuildable projections](Leaderboards%20as%20rebuildable%20projections.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
