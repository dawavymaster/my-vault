---
title: "Idempotent transactions under ambiguous retries"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Idempotent transactions under ambiguous retries

## SMASH production guidance

A timeout tells the caller that the result is unknown, not that a transaction did not happen. Give consequential operations a stable identifier and record their committed result together with the mutation they authorize. Repeating the same operation should return the same outcome without charging again, granting twice or rerolling a pack.

For a Credit purchase, validate the catalogue item and current balance, debit the price, grant ownership and record the operation result in one profile mutation where the existing storage design permits it. Keep presentation outside the transaction. The reveal may be replayed after reconnect using the stored outcome, but replaying it must not consume another pack.

A dangerous failure is recording the receipt in a separate write after granting the item. A crash between those writes permits duplicate grants. Reversing the order can lose the item instead. If an operation spans multiple keys, explicitly design recovery and reconciliation; a per-key atomic update is not a general multi-key transaction.

Validate duplicate requests before completion, after completion and after an artificial response loss. Repeat the operation in a second simulated session with the same identifier. Confirm the saved outcome is stable and metadata remains intact. Bound receipt history through a deliberate retention design that preserves the actual retry requirements, rather than deleting deduplication evidence arbitrarily.

Basis: UpdateAsync transforms one key and can retry its callback. [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md), [Developer-product receipts and durable fulfillment](Developer-product%20receipts%20and%20durable%20fulfillment.md), [Campaign result receipts and reward reconciliation](Campaign%20result%20receipts%20and%20reward%20reconciliation.md), [Daily shop and character packs](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Reward grants independent of reveal animation](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Economy%20and%20progression/Reward%20grants%20independent%20of%20reveal%20animation.md) — Durable grant identity protects entitlements when presentation ends or a request retries.
<!-- /development:bridge -->
