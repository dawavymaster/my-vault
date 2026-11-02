---
title: "EP50 An errored save is an unknown outcome not an empty profile"
date: 2026-10-25
tags: [smashbrain, engineering, persistence, session007]
review_state: primary-source-synthesis-with-isolated-fault-models
---

# EP50 An errored save is an unknown outcome not an empty profile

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

Related: [EP49 Retried transforms must not perform irreversible side effects](EP49%20Retried%20transforms%20must%20not%20perform%20irreversible%20side%20effects.md), [EP53 Selective recovery needs lineage beyond equal field values](EP53%20Selective%20recovery%20needs%20lineage%20beyond%20equal%20field%20values.md), [EP54 Shutdown saving needs bounded admission and honest unfinished work](EP54%20Shutdown%20saving%20needs%20bounded%20admission%20and%20honest%20unfinished%20work.md), [Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md), [INDEX](INDEX.md)
