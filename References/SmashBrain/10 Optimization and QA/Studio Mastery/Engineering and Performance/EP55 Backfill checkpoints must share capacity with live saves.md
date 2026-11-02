---
title: "EP55 Backfill checkpoints must share capacity with live saves"
date: 2026-10-25
tags: [smashbrain, engineering, persistence, session007]
review_state: primary-source-synthesis-with-isolated-fault-models
---

# EP55 Backfill checkpoints must share capacity with live saves

## Narrow source anchor

Roblox's data-store practices state that Open Cloud operations and game servers share experience-level request budget, recommend controlling operational request rates, and warn that replicated hot-key copies are not atomically updated across keys. The limits page also distinguishes request, throughput and partition-related throttling. An administrative process can therefore compete with live persistence even when it runs outside the game server. [Best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices), [Limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).

## Original production scenario

A team wants to backfill a new optional catalog field across existing profiles. The script reads every key and writes a migrated value. It succeeds on a tiny test, then runs without a rate policy while players are active. Live saves begin failing, and a restart of the script repeats completed writes because its checkpoint only says which page it started. The backfill's apparent speed has consumed capacity that player trust depends on.

This study concerns an authorized future operation design, not executing a backfill now. Begin with an immutable transformation revision, precise scope, dry-run mode and a record of expected semantic changes. Identify whether the operation is a schema expansion, a repair or a derived-data refresh. Those cases have different correctness requirements and should not share one unrestricted generic rewrite function.

## Checkpoint meaning and ambiguous outcomes

A page cursor is navigation state, not evidence that every record on the page was successfully transformed. Track logical completion for each selected record through a safe checkpoint strategy. If a process crashes after a write but before recording local completion, rerunning must recognize the same transformation without duplicating a reward or deleting new fields. If a write returns an error, preserve its unknown outcome until the operation-specific verification policy resolves it.

Do not assume listing is a perfect immutable snapshot of a changing population. Define the campaign's selection semantics: a fixed exported manifest, a bounded time window, or an explicitly repeated discovery pass. Keep that definition separate from the storage API's pagination mechanism. A cursor may expire or become unavailable; the recovery design should not depend on an unverified promise that it can always resume forever.

## Transform against current data

Use the actual deployed concurrency and schema policy when applying a change. A dry run performed yesterday is not permission to overwrite today's profile with yesterday's entire value. Re-evaluate the minimal intended transformation against current data and reject unsupported versions or changed prerequisites. The offline selective-recovery witness illustrates a fingerprint guard and conservative lineage requirement, but it is not a production backfill adapter.

For additive changes, preserve fields outside the transformation's ownership. For derived data, keep the source revision that generated the value. For a repair, require incident-specific evidence rather than treating every difference as corruption. A script should produce a no-write outcome for records already correct and a separate review outcome for conflicts. Combining skipped, failed and already-complete records into one success count hides operational risk.

## Protect live traffic before maximizing throughput

Reserve practical headroom for the live workload through a bounded job rate and a pause policy tied to observed service health. A local worker count alone does not control bytes or total requests when each record requires different amounts of work. Count reads, writes, verification reads and retries separately. Record processed bytes as measured serialized payload evidence where available, without pretending local source-file size equals service accounting.

Do not shard a backfill merely to bypass a quota. Sharding may redistribute a per-key bottleneck while leaving shared experience limits unchanged, and it can introduce cross-key consistency problems. Prefer eliminating unnecessary writes, narrowing selected records and batching only where supported and semantically safe. The correct rate is an empirical operating choice, not a number inferred from a fast local Python loop.

## Inspected batch-tool boundary

The official batch processor at commit `135f57923b9e82c1841d35ca24582121c3aa4ca5` makes this recovery problem concrete. Its resume documentation says callback contents are reloaded, previous output is reset, and changed configurations apply to new tasks while existing tasks retain their earlier configuration. Source inspection confirms that Resume.Execute removes and recreates output files; FileIO identifies the specific logs and task records involved. This is a reason to archive evidence before a future authorized resume, not a claim that this session operated the tool. [Resume documentation](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/README.md), [Resume source](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/commands/resume.luau), [File I/O](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/util/fileio.luau).

The validation function creates a cloud Session Task that invokes the callback builder; it is not merely an offline parser. The stage-two utility caches callback text within its process before constructing worker scripts. Therefore review setup code as well as the returned per-item function, and do not treat validation as proof of harmless behavior or edit the file expecting existing workers to change. These conclusions come from reading source, without executing validation or creating a cloud task. [Validator](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/config/validators.luau), [Worker construction](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/util/stage2-util.luau).

For a production plan, pin the executable revision and callback hash separately, retain a before-resume evidence directory, and decide whether mixed worker generations are compatible. Use a new transformation identity when semantics change; keep the old identity for a retry of the same operation. A valid recovery report must explain which revision handled each cohort. This is an original operational requirement, not a guarantee provided by the inspected tool.

## Canary, stop conditions and audit

Use a small explicit synthetic or isolated canary population before any authorized broad operation. Compare semantic results, unknown-field preservation, expected no-ops and conflicts. Define stop conditions for unexpected changes, elevated live failure rates, growing unresolved outcomes or a mismatch between selected and completed record identities. Preserve the input selection, transformation revision, checkpoint and before/after evidence needed to explain each change.

A stopped job is not necessarily a failed migration, and a completed loop is not necessarily a successful one. Report selected, inspected, unchanged, transformed, conflicted, failed and unresolved counts with clear denominators. Keep control records and logs bounded, and avoid exposing full player profiles through routine progress output.

## Claude task prompt

Design a resumable dry-run backfill for one explicit transformation. Specify selection semantics, per-record completion identity, current-value revalidation, live-budget protection and stop conditions. Rehearse crash-after-write, cursor loss, unsupported schema and new fields arriving after the dry run. Produce an audit whose completion claim can be independently checked. Do not obtain credentials, access live data or execute writes as part of this research exercise.

Related: [EP56 Validation commands may execute callback setup](EP56%20Validation%20commands%20may%20execute%20callback%20setup.md), [EP50 An errored save is an unknown outcome not an empty profile](EP50%20An%20errored%20save%20is%20an%20unknown%20outcome%20not%20an%20empty%20profile.md), [EP53 Selective recovery needs lineage beyond equal field values](EP53%20Selective%20recovery%20needs%20lineage%20beyond%20equal%20field%20values.md), [EP54 Shutdown saving needs bounded admission and honest unfinished work](EP54%20Shutdown%20saving%20needs%20bounded%20admission%20and%20honest%20unfinished%20work.md), [Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md), [INDEX](INDEX.md)
