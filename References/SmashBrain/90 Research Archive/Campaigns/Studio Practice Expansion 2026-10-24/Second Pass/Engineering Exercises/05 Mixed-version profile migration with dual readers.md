---
title: "Mixed-version profile migration with dual readers"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "data-migration"]
status: research-study
implementation_tested: false
---

# Mixed-version profile migration with dual readers

## Production failure

A new release changes a player's unlocked moves from a flat list into entries with upgrade levels. New servers write the richer structure. An older server is still running, reads the record, and saves only the fields it understands. Nothing crashes, yet earned upgrades disappear. A unit test of the new migration passes because it never simulates an older writer returning after the migration.

The exercise is a compatibility rehearsal across overlapping server generations. It extends ordinary version transforms by asking which readers and writers may coexist, what each preserves, and whether a rollback can still understand records created by the attempted release. Never rehearse against live profiles.

## Source evidence

[Roblox's data-store versioning documentation](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching) describes hourly version behavior, snapshots, and read caching. Consequently, “there will be a separate historical version for every save” is not a safe recovery assumption. The staged compatibility protocol below is original guidance, not a built-in transactional migration service.

## Original SMASH adaptation

Design an expand, transition, and contract sequence. Expansion adds a new representation while every deployed reader can still consume the old one or deliberately refuse unsupported future data. During transition, writers preserve information they do not own and maintain any explicitly required compatibility representation. Contraction removes the old form only after evidence shows that incompatible writers can no longer update it.

Give the record both a schema revision and a semantic content revision. The first identifies how to decode the structure; the second identifies what a particular catalog entry means. They solve different problems. Record the minimum compatible reader or writer policy explicitly. A newer number is not proof that all older code may safely ignore unknown fields.

Create a compatibility table with rows for old reader, bridge reader, new reader, and rollback reader. Columns contain old, expanded, and contracted records. Each cell states accept, preserve without interpretation, or refuse. Refusal must have a controlled player-facing outcome and must not overwrite the record with defaults. A temporary unavailable profile is preferable to an apparently successful session that destroys ownership.

## Concrete rehearsal

Use local immutable fixture files representing two fake players. One owns the common move; the other owns a retired special variant and an unknown field introduced by another system. Run this sequence: old read, bridge write, new write, delayed old write attempt, rollback read. The expected result is that no permitted operation loses either player's ownership or silently resets upgrade levels.

Model writes through the existing concurrency boundary rather than a naïve “load once, save later” replacement. The exercise should expose stale base revisions and require a fresh transform or rejection. Do not claim an optimistic revision field alone solves all session ownership; integrate with the actual session protection contract described in the first engineering pass.

Make conversion idempotent. Running it twice should not add a second upgrade credit or wrap an already converted value. Give malformed data a distinct diagnostic from unsupported future data. A malformed value may require quarantine and review; future data may be perfectly valid to a newer writer. Neither should trigger a destructive universal reset.

## Rollback and evidence

The rollback package includes the compatibility reader, migration version, fixture set, and the exact configuration that controls writing. Reverting code without reverting an incompatible writer policy is incomplete. Before any authorized deployment, identify the recovery source and rehearse restoration into an isolated destination. A recovery plan that depends on an unavailable per-save backup has not passed review.

Verify unknown write outcomes with the intended cache behavior and current API contract, while accounting for request cost. Do not turn every normal read into a cache bypass. The specific question is whether the previous mutation was committed, not whether the engineer can force a newer-looking timestamp.

## Adversarial checks

Exercise missing revisions, extremely old records, future revisions, duplicate owned identifiers, alias cycles, concurrent reward grants, and a save timeout after apparent completion. Compare semantic ownership sets rather than serialized key order. Confirm that a valid player can continue after a rejected stale write and that retrying does not award anything twice.

A pass includes the compatibility table, a reproducible failure under the unsafe old sequence, and a successful isolated sequence under the proposed bridge policy. It includes no assertion that the live store was migrated. This note is a production design exercise and does not authorize data access or changing active schemas.

## Claude task prompt

“Design a mixed-version migration for one real schema change. Identify every writer that can remain alive, build the reader/writer compatibility table, and demonstrate an old-writer replay against fake profiles. Preserve unknown ownership. Produce a reversible transition and state exactly when contraction becomes safe.”

Related: [Catalog identity remap](06%20Catalog%20identity%20remap%20without%20lost%20ownership.md) · [Release revert](16%20Reverting%20a%20release%20across%20dependent%20versions.md) · [Index](INDEX.md).
