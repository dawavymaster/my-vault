---
title: "Developer-product receipts and durable fulfillment"
tags: [development, engineering, data-and-services ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Developer-product receipts and durable fulfillment

## SMASH production guidance

If SMASH adds or already uses repeatable Robux products, fulfillment must follow the server receipt path rather than a client claim that a purchase prompt closed. Map approved product identifiers to explicit grants, validate the receipt context and record the grant durably with its unique receipt identity. A visual success screen is downstream of fulfillment.

The key design problem is ambiguous completion. A receipt can be encountered again after a response or server failure, so the same purchase must not grant twice. Conversely, marking it complete before the durable grant succeeds can lose the player's purchase. Keep the grant and deduplication record within a coherent transaction design, and preserve the result for later reconciliation.

A failure occurs when separate feature scripts compete to install receipt handling or an unknown product falls through to a generic currency award. Use one owned dispatcher with explicit handlers and a safe unresolved path. Product retirement needs a fulfillment policy for legitimate receipts that arrive after the catalogue changes.

Validate repeated receipts, unavailable profiles, service errors after mutation, player departure and unknown product identifiers using authorized test facilities. Inspect the saved grant and receipt together. This note does not claim any product was purchased, tested or configured, and it does not change the existing Credit-funded Character Pack design.

Basis: Developer products require server receipt processing. [Developer products](https://create.roblox.com/docs/production/monetization/developer-products). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Data and services](INDEX.md), [Idempotent transactions under ambiguous retries](Idempotent%20transactions%20under%20ambiguous%20retries.md), [Profile lifecycle from loading to released ownership](Profile%20lifecycle%20from%20loading%20to%20released%20ownership.md), [Failed loads must not become writable defaults](Failed%20loads%20must%20not%20become%20writable%20defaults.md), [Economy shop and skins](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Economy%20shop%20and%20skins.md)
