---
title: "EP52 Purchase acknowledgement follows durable entitlement evidence"
date: 2026-10-25
tags: [smashbrain, engineering, persistence, session007]
review_state: primary-source-synthesis-with-isolated-fault-models
---

# EP52 Purchase acknowledgement follows durable entitlement evidence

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

Related: [EP49 Retried transforms must not perform irreversible side effects](EP49%20Retried%20transforms%20must%20not%20perform%20irreversible%20side%20effects.md), [EP50 An errored save is an unknown outcome not an empty profile](EP50%20An%20errored%20save%20is%20an%20unknown%20outcome%20not%20an%20empty%20profile.md), [EP51 Queue visibility is not durable completion](EP51%20Queue%20visibility%20is%20not%20durable%20completion.md), [Persistence fault witness guide](Tools/Persistence%20fault%20witness%20guide.md), [INDEX](INDEX.md)
