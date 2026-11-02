---
title: Reliable data and secure service boundaries
tags: [studio-playbook, persistence, security, reliability, engineering]
date: 2026-10-17
status: researched-decision-guidance
implementation: false
---

# Reliable data and secure service boundaries

## Define what the player must not lose

Reliability begins with the player promise: which progression is durable, when ownership becomes effective and what the player sees while confirmation is uncertain. A successful animation is not proof of a successful purchase or saved reward. A failed network response is not proof that a write never happened. Model these outcomes before implementing retries, otherwise retrying can duplicate the very operation intended to protect progress.

Separate three kinds of state: transient match state, recoverable presentation state and durable account state. Saving every particle or combat frame would create unnecessary service work. Losing an uncommitted cosmetic preview is different from losing an acquired item. For each durable operation, name the authoritative service, stable operation identity, intended record change and reconciliation path. Reuse the current profile system if its guarantees fit; do not replace a mature system with an illustrative snippet from this guide.

## Load failure must not authorize default-data writes

Represent not loaded, successfully loaded existing profile, successfully established new profile and failed load as distinct states. Only the appropriate successful states may enter the normal write path. A failed read followed by default construction can silently overwrite a valid account. This failure is especially dangerous because the UI may appear healthy and later autosave without an obvious exception.

The proposal is to make write permission explicit and testable. Features depending on durable inventory should consult the profile's readiness contract instead of assuming a non-nil table means it is safe. The approved UI can communicate temporary unavailability, but engineering should not redesign Theme089/Inked Steel to add that state. Link the existing [failed-load rule](../../Development%20Studies/Data%20and%20services/Failed%20loads%20must%20not%20become%20writable%20defaults.md) when handing the task to Claude.

## Retry the intended operation, not uncontrolled side effects

The official `UpdateAsync` contract can invoke the transform again after another writer changes the key. Returning nil cancels the update, and the transform cannot yield. It also describes preserving user IDs and metadata when those are not intentionally changed. Consequently, a transform should compute the candidate durable state without emitting an external grant, sound, message or analytics event on each invocation. [GlobalDataStore.UpdateAsync](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#UpdateAsync).

Store a stable operation identity where duplicate application must be prevented. If a retry generates a new identity, it cannot reliably recognize its own earlier uncertain result. Define retention and reconciliation for that identity; an unbounded history eventually creates another reliability problem. Different operations need different policies: replacing a profile snapshot is not equivalent to adding currency, and a two-party trade is not automatically an atomic transaction merely because each individual key uses UpdateAsync.

Use a bounded retry policy based on failure category. For an illustrative schedule, `delay(k) = min(cap, base*2^k)*j`, with attempt `k >= 0`, durations in seconds and a chosen jitter factor `j` in `[0.5,1]`. This is an original example, not a platform requirement. Also enforce a maximum deadline, attempt limit, cancellation and global concurrency. Retryable throttling is different from malformed data or a broken schema. Do not make repeated invalid requests forever.

## Durable revision is separate from current revision

Suppose revision 12 is being saved while gameplay creates revision 13. Acknowledging 12 must leave 13 dirty. Capture a serializable snapshot and its revision together; do not acknowledge whichever revision is latest when the request returns. A single local save owner should coordinate autosave, player departure and shutdown, so three paths cannot unknowingly compete over the same pending state.

Session ownership adds another dimension. A delayed former server must not overwrite a newer session's progress. The current system may already provide locking or leases; inspect it before inventing another lock. If using a lease proposal, distinguish lease expiry from a fencing value that prevents a stale writer from committing. A clock-based belief that a session still owns data is insufficient when the durable record says otherwise. Follow [session fencing](../../Development%20Studies/Data%20and%20services/Session%20leases%20and%20stale-writer%20fencing.md).

Service budgets are shared constraints, not evidence that every queued write will complete before shutdown. Current Roblox documentation distinguishes request categories, server and experience limits, per-key throughput and throttling. UpdateAsync consumes read and write budgets, and Open Cloud traffic can share experience budgets with game traffic. Retrieve current limits for the actual API family instead of copying an old formula into a permanent assumption. [Data store limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits).

## Security extends beyond combat remotes

Any client-triggered path that can grant items, spend currency, start expensive work or change another actor deserves an explicit boundary. A prompt, UI button or callback does not become trusted because normal players reach it through a legitimate interface. Use server-known identity, ownership and current eligibility. Bound input size and computation before loading large records or broadcasting effects. Keep secrets and privileged service credentials out of client-visible modules and logs.

Log bounded operation identities, revision transitions and reason categories rather than entire private profiles or hostile payloads. A useful diagnostic explains whether an operation was admitted, persisted, acknowledged or reconciled. It should not need to expose every account field. Define diagnostic retention and access alongside the feature so debug output does not become an accidental second database.

## Competency scenario: the response is lost after a write

Build a future isolated test adapter that can commit a durable change and then simulate an ambiguous response. Retry the same operation, rejoin through another session and inspect the final record. Pass requires exactly one intended economic effect, a recoverable player-facing outcome and no stale-session overwrite. A console showing no errors is insufficient; the authoritative final value and operation history are the evidence.

If currency doubles, inspect identity reuse and whether effects occur outside a deduplicated durable transition. If the player is permanently locked out after the retry, inspect reconciliation and lease recovery. If a newer session loses progress, inspect stale-writer fencing and whether a blind snapshot replacement bypassed it. Keep the test namespace separate from production; this research made no live service calls.

## Competency scenario: failure during save and departure

Load known existing data, mutate it, start saving revision A, create revision B and then trigger departure while A is delayed. Repeat with a failed initial load and with a shutdown deadline. Pass requires no writable defaults after load failure, no false acknowledgement of B, no unbounded retries and an explicit record of what was confirmed durable. The expected loss model must be stated; no shutdown hook can prove immunity to every crash.

Claude's compact handoff should include the operation contract, current library guarantees, one failure matrix and the durable records needed to assess it. The existing [retry and revision recipe](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/02%20Persistence%20retries%20that%20preserve%20intent%20and%20dirty%20revisions.md) already supplies focused bookkeeping guidance. Reuse it instead of rebuilding generic helpers. All service scenarios here are proposed, not executed.

Related: [Index](INDEX.md) · [Idempotent transactions](../../Development%20Studies/Data%20and%20services/Idempotent%20transactions%20under%20ambiguous%20retries.md) · [Data specialist](../../../14%20Studio%20Production/Agents/Data%20and%20Services%20Specialist.md) · [Debugging evidence](05%20Debugging%20performance%20and%20efficient%20evidence.md).
