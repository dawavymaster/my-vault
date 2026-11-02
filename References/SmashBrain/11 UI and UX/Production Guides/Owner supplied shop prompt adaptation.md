---
title: "Owner supplied shop prompt adaptation"
tags: [ui, prompts, security]
date: 2026-10-26
---

# Owner supplied shop prompt adaptation

The owner supplied a generic dark, rounded, purple shop prompt. It is a useful functional specification, not permission to replace Theme089/Inked Steel or restore the rejected outlined rounded-card look.

## Claude implementation brief

Create a responsive shop with an open/close control, clear item icon, name, server-defined price and purchase feedback. Design the actual visual hierarchy in Figma first. Use layouts, padding and aspect constraints where they support the design; do not add UICorner or UIStroke merely because a generic template requests them. Check small phone dimensions, long labels, AutomaticSize, gamepad focus and text readability. Never enlarge the approved HUD to hide layout problems.

Generate the GUI through a LocalScript if requested. Keep the item display config in a ModuleScript, but treat every client field as untrusted. The client sends an item identifier; the server resolves price, entitlement, eligibility and currency, serializes conflicting purchase attempts, grants once, and returns a truthful result. Repeated clicks, unknown IDs, negative values and spoofed prices are explicit tests.

For developer products, prompt through MarketplaceService and resolve fulfillment through ProcessReceipt on the server. Use a persistent receipt identifier and a durable idempotent grant ledger. The reward and receipt state need a storage design that remains consistent across retries and crashes. Do not grant from the prompt-finished event. Unknown products, absent profiles, failed saves and retried receipts require defined handling. Do not claim a basic example is production-safe without testing duplicate and concurrent receipt delivery.

Polish feedback after correctness: short hover/press transitions, clear pending/failed/success states, restrained click sound and consistent spacing. Avoid motion that delays repeated use. Compare against the approved style at the actual viewport size.

Sources: [Developer products](https://create.roblox.com/docs/production/monetization/developer-products), [UI](https://create.roblox.com/docs/ui), [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService). Developer-product documentation inspected in this pass; no live shop was changed.


Related: [Vault home](../../INDEX.md)
