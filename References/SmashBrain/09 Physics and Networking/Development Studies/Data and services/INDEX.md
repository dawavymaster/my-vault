---
title: "Data and services development research"
tags: [index, development, engineering]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Data and services

These notes answer distinct production questions for SMASH Universe. They are researched guidance, not installed changes. Follow current owner rules, inspect current scripts before any future implementation, and preserve only-G stun/knockdown, approved locomotion and the Theme089/Inked Steel UI. Proposed validation scenarios have not been run.

## Protect profile ownership

Start with state and schema before adding any new persistent feature.

- [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md)
- [Session leases and stale-writer fencing](Session%20leases%20and%20stale-writer%20fencing.md)
- [Failed loads must not become writable defaults](Failed%20loads%20must%20not%20become%20writable%20defaults.md)
- [Schema migrations that preserve old ownership](Schema%20migrations%20that%20preserve%20old%20ownership.md)
- [Serialization contracts for durable profiles](Serialization%20contracts%20for%20durable%20profiles.md)

## Settle consequences once

These notes distinguish a committed grant from its display and explain retry recovery.

- [Idempotent transactions under ambiguous retries](Idempotent%20transactions%20under%20ambiguous%20retries.md)
- [Developer-product receipts and durable fulfillment](Developer-product%20receipts%20and%20durable%20fulfillment.md)
- [Campaign result receipts and reward reconciliation](Campaign%20result%20receipts%20and%20reward%20reconciliation.md)
- [Daily and weekly rollover without double claims](Daily%20and%20weekly%20rollover%20without%20double%20claims.md)
- [Daily shop rotation with a versioned catalogue](Daily%20shop%20rotation%20with%20a%20versioned%20catalogue.md)

## Operate under load and failure

Use this route for unsaved revisions, service errors, restoration and bounded history.

- [Autosave scheduling with dirty revisions](Autosave%20scheduling%20with%20dirty%20revisions.md)
- [Request budgets and service backpressure](Request%20budgets%20and%20service%20backpressure.md)
- [Shutdown draining and the limits of final saves](Shutdown%20draining%20and%20the%20limits%20of%20final%20saves.md)
- [Backup restoration as a reviewed reconciliation](Backup%20restoration%20as%20a%20reviewed%20reconciliation.md)
- [Retention boundaries for diagnostics and receipts](Retention%20boundaries%20for%20diagnostics%20and%20receipts.md)

## Build derived and temporary services

Treat rankings as projections and messages as refresh hints; durable entitlements remain recoverable.

- [Leaderboards as rebuildable projections](Leaderboards%20as%20rebuildable%20projections.md)
- [Memory-store queues for temporary coordination](Memory-store%20queues%20for%20temporary%20coordination.md)
- [Cross-server messages as refresh hints](Cross-server%20messages%20as%20refresh%20hints.md)

## Evidence boundary

Official source links in each note establish narrowly stated platform capabilities. The proposed architecture, failure analysis and validation scenarios are original SMASH applications. Existing game notes supply dated context and must be compared with current scripts before implementation. No new runtime passes, service transactions, downloads or game changes are claimed.

Primary references used in this discipline: [Data stores](https://create.roblox.com/docs/cloud-services/data-stores), [Data store error codes and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits), [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores), [Cross-server messaging](https://create.roblox.com/docs/cloud-services/cross-server-messaging), [Player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing), [Developer products](https://create.roblox.com/docs/production/monetization/developer-products), [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore), [Data store versioning listing and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching).

Related: [Development research](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Production pipeline and constraints](../../../14%20Studio%20Production/Knowledge/Topics/Production%20pipeline%20and%20constraints.md)

<!-- development:specialist -->
## Specialist and cross-discipline work

[Data and Services Specialist](../../../14%20Studio%20Production/Agents/Data%20and%20Services%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->
