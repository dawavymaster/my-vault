"""One-time authoring source for session007's original research studies."""
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parent.parent
studies={
49:('Retried transforms must not perform irreversible side effects','''
## Narrow primary evidence

Roblox documents that UpdateAsync may invoke its transform again after another server changes the key, discarding an earlier transform result. The callback cannot yield, returning nil cancels the update, and existing user IDs/metadata need to be returned when preserving them. These are callback semantics, not a guarantee that arbitrary external side effects will be undone. [GlobalDataStore.UpdateAsync](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#UpdateAsync).

## Original failure to investigate

A match reward transform calculates the new balance and also sends a celebration, grants an unrelated object or appends to an external log. A competing writer forces the transform to run again. The final stored balance can be correct while the external action happens twice. A test that checks only the final balance reports success and misses the actual player-facing defect.

Keep the transform focused on deriving a proposed value from the supplied current value and a stable operation description. Generate the operation identity and any required random decision before entering the retryable callback, under the appropriate authoritative policy. Reuse the same description when retrying an ambiguous outcome. Creating a fresh identity on every retry turns one intended award into several apparently different awards.

The transform should not mutate the supplied record in place or rely on a captured stale profile as its authoritative base. Preserve unrelated fields through the existing schema policy. If the callback uses metadata or associated user IDs, make their preservation explicit in the deployed wrapper. The local witness models one value envelope only; it does not exercise Roblox's separate metadata return slots, so those require a separate service-adapter review.

## Executed interleaving evidence

The new Python artifact enumerates all twenty order-preserving interleavings of two actors, each performing read, transform and commit. Its compare-and-set cell causes a rejected proposal to be recomputed from the new current value. This is a deliberately small concurrency model inspired by the documented retry condition, not a reproduction of Roblox's storage backend.

For two distinct operations awarding ten and twenty, every enumerated schedule finishes with thirty. For two attempts using the same operation identity and amount, every schedule finishes with ten. Some schedules require three transform invocations across the two callers. A deliberately defective external-notice control emits more notices than durable awards because notices from discarded proposals cannot be retracted.

This gives Claude a useful diagnostic distinction: a state invariant can pass while an effect invariant fails. The model also rejects the same identity paired with a different amount, preserves unknown fields, and leaves its input snapshot unchanged. These tests are actual offline executions. They do not prove the live save module is idempotent or that twenty schedules cover every real failure.

## Commit evidence and presentation

Triggering a celebration after a successful API response is better than doing it in the transform, but still needs a presentation identity. A response can be lost after commitment, and a later recovery can rediscover an award that was already displayed. Keep durable entitlement, acknowledgement and optional celebration as related but separate states. The player must retain the entitlement even if a cosmetic notification is suppressed or the connection closes.

Do not interpret this as permission to split a balance and its deduplication marker into separate keys. If the two values must change together, use a consistency boundary the existing persistence system actually supports. A callback that safely updates one key does not make a second independent key part of the same transaction. Cross-key designs require their own recovery protocol, not an optimistic comment saying the writes are atomic.

## Failure signatures and acceptance

Investigate repeated celebration with a single stored award, unknown-field disappearance after an otherwise successful save, and an operation identity that changes across retry logs. Record transform invocation count separately from logical operation count and durable commit observation. A single user action can legitimately invoke the transform more than once; counting callbacks as purchases or rewards corrupts diagnostics.

Acceptance requires the final entitlement invariant, stable operation identity, no irreversible callback-side action, preservation of fields outside the operation's ownership and a clear response to identity/payload mismatch. Keep the current progression system and gameplay unchanged during research. If a candidate changes retry behavior, reproduce a conflict before approving it; do not accept a single sequential happy-path test as evidence.

## Claude task prompt

Inspect one existing UpdateAsync transform and list every captured dependency and external side effect. Build a bounded two-writer conflict fixture. Demonstrate the unsafe external-notice result as well as the final stored value. Keep the callback pure, preserve metadata through the real adapter, and explain how durable entitlement is distinguished from optional presentation. Report which interleavings were tested and which platform semantics remain unverified.
''',[50,52,48]),
50:('An errored save is an unknown outcome not an empty profile','''
## Primary source boundary

Roblox's caching guidance warns that a write can return an error while its backend outcome still needs verification. It recommends an immediate verification read with DataStoreGetOptions.UseCache=false; normal reads can use a local four-second cache, and caches belong to particular data-store instances. Bypassing cache consumes service budget. [Versioning, listing and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching).

## Original decision problem

A save request times out. The server now has three different questions: did the backend commit, is the local session still entitled to write, and what should the player see while the answer is unknown? Collapsing these into a boolean success flag encourages dangerous behavior such as loading defaults, refunding twice or retrying with a new operation identity.

Represent outcome evidence explicitly. A successful fresh read containing the exact operation identity and expected payload supports a committed classification. A failed verification read leaves the outcome unknown. A cached read that lacks the marker is not evidence that the write failed. A successful fresh read without the marker means it was not observed in that read; the next action still depends on concurrency, session ownership and the operation's retry contract.

Do not use a balance threshold as a substitute for operation identity. If the player already had one hundred coins and the proposed award was ten, a balance of at least ten proves nothing about that award. Likewise, a newer record revision does not tell which operation produced it. Verification needs evidence specific enough to distinguish this mutation from other legitimate activity.

## Actual offline counterexample

The new artifact injects two different faults: an error before commitment and an error after commitment. Both return the same error response to the caller, while the actual stored states differ. This directly demonstrates why the response alone cannot determine what happened.

In the committed-error case, an old cached snapshot lacks the award marker and remains inconclusive. A declared fresh read sees the marker. Retrying the same operation identity converges to one award. Another test distinguishes a failed read from a successful read of an absent profile, and another rejects a stored marker whose amount conflicts with the requested identity. These are fake-adapter states, not actual network failures or an assertion about a particular engine cache after an error.

## The fallback profile boundary

If loading cannot establish a trustworthy profile, any temporary defaults must remain visibly unsaveable in the server's state machine. A convenient UI value of zero must not become a durable overwrite. Disable or defer operations that require authoritative persistent ownership until their prerequisites are known. Explain temporary unavailability without falsely telling the player that their inventory is empty or that a purchase has been refunded.

Separate display state from write state. The client can show a loading panel, cached cosmetic preference or retry affordance while the server retains an unresolved profile status. That does not authorize spending currency, granting durable unlocks or replacing stored data. Keep existing session fencing; a fresh read does not itself transfer session ownership to the caller.

## Bounded verification and diagnostics

Verification reads should answer a concrete ambiguity. Bypassing cache for every ordinary read increases work and can worsen an incident. Use the current wrapper's budget and retry policy, cap attempts, and record unresolved operations for the appropriate recovery route. A failed verification is not a reason to spin an immediate infinite read loop.

Useful trace fields are logical operation ID, session identity, request phase, response class, verification freshness, observed marker and next decision. Avoid dumping entire profiles into logs. Aggregate error rates should use logical operations and final evidence states as well as request attempts; retries can inflate request counts without representing additional player actions.

## Acceptance checks

Exercise failure before commit, failure after commit, stale cache, failed fresh read, genuine missing profile, conflicting marker and ownership change during verification. A valid candidate never overwrites real data with fallback defaults and never invents a second logical award while recovering the first. It also eventually resolves supported recoverable cases rather than leaving every profile permanently locked.

## Claude task prompt

Replace an ambiguous save boolean in the design with explicit evidence states. Show the two fault timings that produce the same error response but different backend results. Demonstrate why a cached absence and a failed read are not equivalent to missing data. Preserve the current session contract and use bounded verification. Do not claim a real save recovered unless the actual supported environment was tested and its exact operation identity was observed.
''',[49,53,54]),
51:('Queue visibility is not durable completion','''
## Narrow source evidence

MemoryStoreQueue.ReadAsync temporarily hides items rather than deleting them. RemoveAsync uses the read identifier, and an attempt after the invisibility timeout has expired has no effect. Roblox's memory-store guidance says temporary data should not be used for records that must survive expiration. These facts make duplicate delivery and eventual expiry part of the design. [Queue reference](https://create.roblox.com/docs/reference/engine/classes/MemoryStoreQueue), [Memory-store practices](https://create.roblox.com/docs/cloud-services/memory-stores/best-practices).

## Original failure sequence

A background worker takes a match-result job, applies the player's durable reward, then crashes before removing the queue item. After the invisibility interval, another worker receives it. If processing means blindly adding currency, the second worker grants twice. If the first worker removes the queue item before committing the reward, a crash in the opposite gap can lose the only work record.

Use an operation identity that survives redelivery. The durable consequence must be safe to recognize as already completed. Queue removal acknowledges handling of the temporary delivery; it is not the durable proof that the player owns the reward. Keep those identities and state transitions separate in both code and logs.

The familiar phrase at-least-once processing also needs a boundary. Temporary storage can expire before any worker handles an item. An expiry policy that is appropriate for a matchmaking request may be unacceptable as the sole record of a promised durable entitlement. A queue can transport work without being its permanent source of truth. If the design needs durable recovery after prolonged unavailability, establish that source explicitly.

## Executed crash-boundary witness

The offline queue model exposes one item with a declared expiry and visibility interval. Worker one claims it, commits an idempotent award and disappears before acknowledgement. Worker two claims the reappearing item and processes the same identity. The final balance contains one award, and the second valid acknowledgement removes the item.

A separate negative control acknowledges before work and then simulates a crash. The queue has no item left while the durable balance remains unchanged. Another test shows that an unprocessed temporary item can expire. Tests also demonstrate that an old claim identifier cannot remove a new claim and that the exact visibility boundary follows the declared model policy. No MemoryStore API was called, and the model does not emulate service ordering, priorities, partitions or throughput.

## Worker leases and slow work

A visibility interval does not grant unlimited exclusive ownership. If work can outlast it, another worker may start the same logical job. Do not merely increase the timeout until the common case stops failing. Measure processing duration and make duplicate handling correct first. Choose a practical timeout with an explicit slow-work policy, while remembering that longer hiding can delay recovery after a crashed worker.

An old worker can also resume after a new one has completed. Its durable mutation must still be guarded by the operation identity and current profile/session policy. An obsolete queue token should not be used to clean up a newer delivery. Record logical job ID and delivery/claim identity separately so a late log line can be interpreted correctly.

## Backpressure and expiration

Track oldest useful job age, redelivery count, durable completion and acknowledgement outcome. Queue depth alone can be misleading: a small queue full of expired usefulness is not healthy, while a large but rapidly draining queue may be within the supported envelope. Distinguish jobs that can be safely dropped from promises that require a durable pending record and a recovery process.

If a permanent pending record is used, its publication to the queue has its own crash gap. A repair scan or other supported outbox process must discover pending work whose queue publication failed. Do not claim atomicity between a DataStore write and a MemoryStore add. The chosen existing framework may already provide a recovery route; inspect it before introducing another system.

## Acceptance and Claude task prompt

Draw the crash points before claim, after claim, after durable work and before/after acknowledgement. Reproduce duplicate delivery and acknowledge-before-work loss with fake services. Include item expiry and an old worker resuming. Prove the durable consequence converges under retry, and identify what recovers unpublished or expired work. Do not turn a temporary queue into the only copy of player ownership, and do not claim the offline lease model establishes live service reliability.
''',[49,50,55]),
52:('Purchase acknowledgement follows durable entitlement evidence','''
## Narrow platform contract

MarketplaceService.ProcessReceipt handles developer-product receipts on the server. Its documentation permits concurrent handling of one purchase on different servers and non-deterministic ordering of pending purchases. Returning NotProcessedYet does not create a timed retry loop. Even a PurchaseGranted response can remain unresolved if backend acknowledgement is not recorded. PurchaseId identifies a specific purchase. [ProcessReceipt reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#ProcessReceipt).

## Original production distinction

A purchase prompt closing successfully, an animation playing and a callback returning are different events from a durable entitlement being safely recorded. Treat the player's purchased benefit as the important invariant. A polished success screen must not hide uncertainty about whether the benefit was stored, and a repeated callback must not create another entitlement merely because the first acknowledgement was lost.

Build the handler around the existing trusted product catalog and persistence framework. ProductId selects the intended grant policy; PurchaseId identifies the operation. The same product can be purchased more than once, so deduplicating by ProductId alone can deny valid later purchases. Deduplicating only in server memory can fail across a rejoin or concurrent server handling.

Where the data model allows it, keep the entitlement change and its processed identity inside one supported atomic record boundary. Roblox's data-store practices recommend keeping values that must change atomically in the same key. This does not prescribe a replacement for the existing session system, and it does not make separate keys transactional. [Data-store practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices).

## Concrete failure matrix

Before commitment, a transient failure means the handler lacks proof that the purchase benefit was granted. After commitment but before a response, the same logical purchase must be recognized when it returns. After a successful local acknowledgement but a lost platform acknowledgement, a later callback can still need to return the correct decision without granting again.

Two callbacks can also overlap while a player moves between servers. Review the deployed profile ownership and atomic update behavior. A local mutex in one process does not serialize another process. A session lock can prevent an unauthorized writer, but the handler still needs a supported path for a legitimate unresolved receipt once the appropriate session owns the profile.

The new offline interleaving artifact demonstrates that two attempts with one identity can converge to one stored award under its synthetic single-key contract. It does not implement ProcessReceipt or establish the current game's purchasing correctness. Its award amount is an invented fixture, not a proposed product price, monetization change or live transaction.

## Do not promise a retry that does not exist

If the handler returns NotProcessedYet, a generic message saying completion will retry in five seconds is not supported by the documented callback behavior. State the unresolved condition honestly and follow the project's established recovery UX. Do not tell the player to buy the product again as a repair strategy. A second valid purchase has its own identity and should not be confused with retrying the first.

Unrecognized products and missing profile prerequisites need a deliberate policy. Do not acknowledge a product merely to silence an error when the benefit has not been granted. Conversely, an already durably granted identity should not remain blocked because optional celebration content failed to load. Separate entitlement evidence from cosmetic presentation and optional analytics.

## Retention, catalog changes and observability

Keep a documented retention strategy for processed purchase identities. Removing markers solely to shrink a profile can allow an old unresolved callback to look new. If the catalog changes, preserve enough semantic identity to understand the original benefit. A familiar product name is not sufficient evidence that a new handler grants the same thing.

Log bounded receipt-state transitions with sensitive data minimized. Distinguish callback attempts, logical purchases, durable grants and acknowledgements. A healthy count of callback returns is not a trustworthy measure of fulfilled entitlements. Avoid running live purchases to test research code; use the supported isolated environment and the actual existing module when an implementation task is authorized.

## Acceptance and Claude task prompt

For one existing product handler, identify the authoritative catalog, purchase identity, durable grant boundary and acknowledgement policy. Rehearse duplicate concurrent callbacks, an unknown commit result, missing profile, unknown product and repeated acknowledgement. Show that valid separate purchases both work while one repeated purchase grants once. State the documented retry triggers and do not invent a timed retry guarantee. Keep all testing synthetic until a separately authorized platform pilot exists.
''',[49,50,51]),
53:('Selective recovery needs lineage beyond equal field values','''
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
''',[50,55,49]),
54:('Shutdown saving needs bounded admission and honest unfinished work','''
## Primary operational boundary

Roblox documents that BindToClose functions run concurrently and the server waits up to thirty seconds for them before shutdown. GetRequestBudgetForRequestType reports currently available budget. Data-store limits and retry guidance separately describe throttling and bounded, ordered retries. These are constraints on a save opportunity, not proof that every pending record will be persisted. [BindToClose](https://create.roblox.com/docs/reference/engine/classes/DataModel#BindToClose), [Budget API](https://create.roblox.com/docs/reference/engine/classes/DataStoreService#GetRequestBudgetForRequestType), [Limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).

## Original failure case

A server accumulates unsaved changes throughout a long session and starts one new save task per player during shutdown. All tasks retry immediately on failure. The resulting burst consumes limited service capacity, callbacks wait, and the deadline arrives with some writes still ambiguous. A log line saying that shutdown saving started becomes the only evidence, yet the UI later implies everything was saved.

Treat shutdown as the final bounded opportunity in a normal persistence lifecycle. Periodic saves and meaningful durable checkpoints reduce the work that remains. Shutdown should not be the first time a critical entitlement is made durable. The correct cadence depends on the existing session-lock, request budget and progression design; do not copy a universal interval from a sample into the live project.

## Admission, ordering and overlapping close paths

Player removal and server shutdown can both ask to finalize the same profile. Use the current profile owner to coalesce those requests and preserve their per-key ordering. Starting two independent finalizers can produce duplicate retries or release ownership before another finalizer finishes. A local state such as releasing should prevent new ordinary mutations while allowing the existing save owner to complete its defined work.

A budget observation is not a reservation. Other work can consume capacity between checking and issuing a request. Keep error handling even when a budget check looked healthy. Limit concurrent requests according to the actual adapter and measured workload, and distinguish queued, issued, committed, verified and unresolved records. A cap of ten workers in a hypothetical fixture is a test parameter, not a production recommendation.

## Retry policy under a deadline

Roblox's best practices recommend backoff with jitter, attempt caps and per-key retry order. They also warn that a failed write can have an unknown outcome. A shutdown retry policy must account for both the deadline and ambiguity; it cannot blindly declare failure and submit a new logical reward. [Data-store practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices).

Stop admitting work that cannot usefully complete under the chosen policy, but do not call that work saved. A deadline-aware scheduler should record what remains and why. Cancellation of a local waiting coroutine does not establish that an already issued backend operation was cancelled. Keep unresolved operation identities available to the recovery design rather than resetting them on the next join.

Do not sleep for the entire shutdown window just to keep the process alive. Tie completion to actual owned tasks and retain enough time for required finalization. Conversely, returning immediately after spawning unowned background coroutines can allow shutdown before they finish. The exact deployed framework may already manage these lifetimes; inspect it before introducing another layer.

## Falsifiable isolated rehearsal

Build a fake adapter that assigns declared durations and outcomes to saves: success, pre-commit failure, post-commit error, throttling and indefinite delay. Simulate simultaneous player removal and shutdown, with new mutations refused once release begins. Record the timeline and final evidence state for each logical profile. Vary the worker cap and workload ordering, retaining the same fixture inputs.

This session's persistence artifact covers the pre/post-commit ambiguity used by such a rehearsal. It does not execute BindToClose or simulate Roblox's service capacity. No actual shutdown duration, save throughput or completion rate was measured. A future engine pilot must identify its exact environment and avoid touching real profiles.

## Acceptance and Claude task prompt

Inspect the current finalization owner and its overlap with autosave and PlayerRemoving. Rehearse a deadline with mixed outcomes and identify every record that remains unknown. Verify per-key ordering, no duplicate finalizer, no false saved status and a supported next-session recovery path. Preserve authoritative operation identities. Report completion coverage by evidence state and never turn a deadline, coroutine exit or started-task count into a durability guarantee.
''',[50,51,55]),
55:('Backfill checkpoints must share capacity with live saves','''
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
''',[50,53,54])
}

for n,(name,text,related) in studies.items():
    title=f'EP{n:02d} {name}'
    (ROOT/(title+'.md')).write_text(f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [smashbrain, engineering, persistence, session007]\nreview_state: primary-source-synthesis-with-isolated-fault-models\n---\n\n# {title}\n\n'+text.strip()+'\n\nRelated: PLACEHOLDER\n',encoding='utf-8')
for n,(_,_,related) in studies.items():
    path=next(ROOT.glob(f'EP{n} *.md'))
    links=[]
    for target in related:
        p=next(ROOT.glob(f'EP{target:02d} *.md'));links.append(f'[{p.stem}]({quote(p.name)})')
    links+=['[Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md)','[INDEX](INDEX.md)']
    path.write_text(path.read_text(encoding='utf-8').replace('PLACEHOLDER',', '.join(links)),encoding='utf-8')

guide='''---
title: "Persistence fault witness guide"
date: 2026-10-25
tags: [smashbrain, engineering, synthetic-evidence, persistence]
review_state: executed-offline-python
---

# Persistence fault witness guide

This original standard-library artifact explores a finite set of persistence failures without service access. It makes no Roblox requests, uses no credentials, changes no player data, and installs nothing. It is a fake single-key compare-and-set cell, a one-item temporary queue model and a conservative local recovery planner. These are tools for reasoning and falsifying unsafe designs, not production replacements for the game's existing persistence framework.

The [implementation](persistence_fault_witness.py) and [tests](test_persistence_fault_witness.py) are original. The [diagnostic receipt](../Records/session007-diagnostic.json), [test output](../Records/session007-test-output.txt) and [witness data](../Records/session007-witness.json) identify exactly what ran.

```text
python -B -m unittest test_persistence_fault_witness -v
python -B persistence_fault_witness.py
```

Twenty-five test methods cover seven transform cases, five ambiguous-write cases, five queue cases and eight recovery cases. Two transform methods each enumerate the twenty order-preserving schedules of A/B read, transform and commit. The schedules are cases inside those methods, not forty extra tests. A deliberately defective external-notice control shows why a correct final value does not prove callback-side effects occurred once.

The unknown-write fixture makes failure-before-commit and failure-after-commit return identical error responses. Verification distinguishes fresh evidence, cached evidence and a failed read. The queue fixture demonstrates crash-after-work redelivery, acknowledgement-before-work loss, temporary expiry and obsolete claim identifiers. No actual queue implementation, receipt callback or cache was exercised.

The recovery planner changes only explicitly selected top-level fixture fields. It requires externally supplied application field-mutation lineage for a correction, rejects unknown or changed lineage even when current values equal bad values, and guards the current record by a strict JSON fingerprint. It distinguishes absence from null and boolean values from numeric values. This per-field lineage is an assumption supplied by a synthetic application journal; Roblox does not automatically provide it. A local fingerprint does not substitute for an atomic production write boundary. The apply helper consumes its internally generated trusted plan; it is not a validator for arbitrary untrusted recovery documents. Its strict JSON fixture format is a limited local subset, not a Roblox serializer.

The tests do not prove arbitrary concurrency safety, distributed consensus, receipt fulfilment, shutdown saving, service quotas or performance. Twenty schedules cover only two modeled writers with three phases each. The temporary queue has one item and explicit synthetic time. Recovery fixtures are small and have known incident inputs. Current session locking, schema compatibility and any real framework must be inspected separately before a future implementation change.

Related: LINK49, LINK50, LINK51, LINK53, [INDEX](../INDEX.md)
'''
for n in (49,50,51,53):
    p=next(ROOT.glob(f'EP{n} *.md'));guide=guide.replace(f'LINK{n}',f'[{p.stem}](../{quote(p.name)})')
(ROOT/'Tools'/'Persistence fault witness guide.md').write_text(guide,encoding='utf-8')

path=ROOT/'FUTURE GAPS.md';text=path.read_text(encoding='utf-8')
extra='''37. **Persistence adapter conflict evidence:** inspect the real transform metadata/session contract and reproduce callback re-entry in an isolated adapter; current two-writer schedules are synthetic.
38. **Unknown-save verification:** verify actual cache identity, operation markers and ownership under a supported service test. No real profile, cache or error response was touched.
39. **Receipt and queue recovery:** inspect existing product and background-job handlers for concurrent delivery, acknowledgement gaps and expiry. Offline awards are invented fixtures, not purchases.
40. **Repair causality:** determine whether trustworthy per-field mutation lineage exists before proposing selective repair. Equal current/bad values alone are insufficient; no live repair is authorized.
41. **Shutdown and operational load:** rehearse bounded finalization and backfill traffic using the actual adapter and an isolated population. No service throughput, deadline success rate or live-budget improvement was measured.

'''
if '37. **Persistence adapter conflict evidence:**' not in text:path.write_text(text.replace('Every future performance claim',extra+'Every future performance claim'),encoding='utf-8')
print('Wrote EP49–55, persistence witness guide and future evidence gaps.')
