---
title: "Schema migrations that preserve old ownership"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Schema migrations that preserve old ownership

## SMASH production guidance

A profile schema change must account for years of possible player history, not only a freshly created test account. Store an explicit schema version and implement small, ordered migrations from supported versions. Validate the input before migration, preserve unknown ownership that may represent retired content, and validate the output before allowing it to become writable.

For SMASH, removing a skin from the current shop should not erase a player's saved ownership. Separate catalogue availability from durable entitlement. Quest-period fields, equipped skins and campaign ranks may evolve at different rates; a single migration must not accidentally reset unrelated systems because a default table omitted them.

A failure occurs when a migration runs twice after a retry and awards a one-time bonus twice. Another is saving partially migrated data when a later step fails. Treat the migration as a pure transform of a copied record, with version advancement only after the entire transform succeeds. Economic grants need their own idempotent evidence.

Keep fixtures for each supported historical version, malformed records, missing optional fields and future versions. Compare meaningful before-and-after fields and verify a second migration pass is unchanged. Plan rollback compatibility before deployment: an older server may be unable to read a newer schema. This note authorizes no data migration; implementation requires current schema inspection and isolated test stores.

Basis: Data stores persist structured values across sessions. [Data stores](https://create.roblox.com/docs/cloud-services/data-stores). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md), [Serialization contracts for durable profiles](Serialization%20contracts%20for%20durable%20profiles.md), [Backup restoration as a reviewed reconciliation](Backup%20restoration%20as%20a%20reviewed%20reconciliation.md), [Data and persistence](../../SMASH%20Production/Data%20and%20persistence.md)
