---
title: "Retention boundaries for diagnostics and receipts"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Retention boundaries for diagnostics and receipts

## SMASH production guidance

Keeping every event forever makes profiles larger and investigations harder. Classify records by purpose: active progression, durable entitlement, transaction deduplication, short-term diagnostics and public projections. Each class needs a retention rationale and deletion path. Do not use one arbitrary age cutoff for both cosmetic traces and purchase evidence.

For SMASH, actor movement samples may be useful only during a bounded debugging session, while owned skins and unresolved receipt records have a different lifetime. Keep sensitive diagnostic details out of replicated profile views. Associate stored records with the identity necessary to locate them later, and document which caches or leaderboard projections also contain that identity.

A failure occurs when deleting a profile but leaving a background worker able to recreate it from an old snapshot. Another is removing deduplication receipts while their originating operations can still be retried, producing duplicate grants. Deletion and compaction must coordinate with session ownership, queued writes and recovery mechanisms.

Validate a retention procedure on synthetic profiles: compact expired diagnostics, preserve active entitlements, stop stale writers and inspect derived stores. Record what was removed and what intentionally remains without logging the deleted content itself. This note is an engineering data-minimization design, not legal guidance or a claim that a particular retention period is required by Roblox or any jurisdiction.

Basis: Data-store listing and versions affect recovery and maintenance. [Data store versioning listing and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Serialization contracts for durable profiles](Serialization%20contracts%20for%20durable%20profiles.md), [Session leases and stale-writer fencing](Session%20leases%20and%20stale-writer%20fencing.md), [Backup restoration as a reviewed reconciliation](Backup%20restoration%20as%20a%20reviewed%20reconciliation.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
