---
title: "EP53 Selective recovery needs lineage beyond equal field values"
date: 2026-10-25
tags: [smashbrain, engineering, persistence, session007]
review_state: primary-source-synthesis-with-isolated-fault-models
---

# EP53 Selective recovery needs lineage beyond equal field values

## Narrow primary evidence

Roblox documents hourly version behavior rather than a retained version for every write. It also provides version listing/retrieval and a snapshot mechanism. Therefore an incident plan cannot assume that any arbitrary intermediate save is recoverable. Version availability must be inspected, not inferred from a timestamp in a support report. [Data-store versioning](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching).

## Original recovery problem

A defective release resets coins to zero. Before the team repairs the incident, the player earns another win, changes an audio preference and unlocks an unrelated cosmetic. Restoring the entire old profile can fix coins while deleting legitimate later progress. A recovery plan needs both the intended correction and a precise statement of what must be preserved.

Collect an immutable known-good record, the known-bad transformation or record, the current record and the evidence identifying affected fields. Preserve these inputs before proposing a repair. Do not begin by writing the old version back to production and then discovering what was lost. The research task does not authorize reading or altering live player data; all examples here are invented fixtures.

## Equal values do not establish unchanged history

A tempting rule says: if the current coins equal the corrupted coins, restore the old value. That can fail through an ABA history. The value becomes zero through corruption, later rises legitimately, and later returns to zero through legitimate spending. Equality with the corrupted value does not prove the field has been untouched since the incident.

The offline recovery model therefore requires an externally supplied application-level mutation lineage for a field it would change. Missing lineage or a changed field revision blocks that automatic proposal, even when the values match. Roblox does not provide this per-field evidence contract automatically. It could come from a carefully designed application journal, or it may simply be unavailable. Unavailable evidence is a conflict for review, not a reason to guess.

That journal must itself have a completeness contract. Every writer that can mutate the field must advance its lineage under the same relevant consistency boundary. An older server that changes a value without advancing the revision invalidates the proof. Reset counters, missing events or a convenient default revision of zero cannot establish an unchanged history. If the existing system never recorded this evidence, the repair tool cannot manufacture it retrospectively from equal values.

## Executed selective repair

The synthetic fixture has known-good coins fifty and known-bad coins zero. The current profile still has the bad coin value, but has a later win, updated settings and a new unlock. With declared unchanged coin lineage, the plan restores only coins and preserves the other fields. A full-snapshot replacement is an explicit negative control because it loses legitimate current information.

Other tests reject a later change to coins, a same-value ABA history, missing history and a stale plan whose current-record fingerprint no longer matches. Tests distinguish an absent field from a present null and distinguish boolean true from numeric one. These distinctions matter because a permissive language comparison can hide data-shape changes. The planner is deliberately restricted to selected top-level fields in small local JSON fixtures.

## A plan is not an authorization or transaction

The plan records the expected current fingerprint, exact field changes and unresolved conflicts. Applying it to a different current value is rejected. In a real service, a local hash check followed by a separate unguarded write would still have a race. The actual write must use the deployed concurrency and ownership boundary and revalidate against the current value there. This session did not perform that operation.

A fingerprint protects identity of the inspected input; it does not prove that the backup was correct or that the selected fields are the only ones affected. Keep provenance for the backup, incident interval, transformation revision and semantic checks. The repair should have a readable dry-run result showing additions, removals and preserved fields. Avoid a giant serialized diff that hides meaningful entitlement changes among key-order noise.

## Acceptance and rollback of the repair

Rehearse the repair against synthetic records covering unaffected users, entirely bad records, partial legitimate progress, missing versions, unsupported future schemas and conflicting field histories. Require a no-write outcome for conflicts. Test that rerunning the repair is harmless when the intended result is already present. Record an immutable pre-repair snapshot for any later authorized real operation, with access and retention following the project's actual rules.

Recovery success includes preserved legitimate progress and interpretable evidence, not merely restoration of one visible number. The player-facing outcome should distinguish confirmed repair from unresolved review. Do not promise complete restoration when the necessary version or causal history does not exist.

## Claude task prompt

Create a dry-run selective recovery proposal from known-good, known-bad and current synthetic records. Identify the evidence proving each chosen field was not legitimately changed later. Include an ABA counterexample and a stale-plan race. Preserve unknown fields and refuse unsupported histories. Show the real storage boundary that would be required for an authorized apply, without executing it during research.

Related: [EP50 An errored save is an unknown outcome not an empty profile](EP50%20An%20errored%20save%20is%20an%20unknown%20outcome%20not%20an%20empty%20profile.md), [EP55 Backfill checkpoints must share capacity with live saves](EP55%20Backfill%20checkpoints%20must%20share%20capacity%20with%20live%20saves.md), [EP49 Retried transforms must not perform irreversible side effects](EP49%20Retried%20transforms%20must%20not%20perform%20irreversible%20side%20effects.md), [Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md), [INDEX](INDEX.md)
