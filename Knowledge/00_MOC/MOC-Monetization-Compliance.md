---
title: "MOC: Monetization, Analytics & Compliance"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - monetization
---

# MOC: Monetization, Analytics & Compliance

## TL;DR
- Domain hub: 7 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 0 are new gap notes in `Knowledge/08_MONETIZATION_ANALYTICS_&_COMPLIANCE`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[MarketplaceService - Engine Reference Card|MarketplaceService]]: Prompts: `PromptGamePassPurchase`, `PromptProductPurchase`, `PromptPurchase` (assets), `PromptSubscriptionPurchase`.
- [[Developer Products and ProcessReceipt|Developer Products]]: Consumable purchases; fulfilled only in `MarketplaceService.ProcessReceipt`.
- [[References/LihFolk/11 Monetization Publishing and Live Ops/Game Passes|Game Passes]]: One-time permanent purchase per player; check with `UserOwnsGamePassAsync(userId, passId)`.
- [[Badges and Achievement Design|Badges]]: Award server-side: `BadgeService:AwardBadge(userId, badgeId)` (yields, can fail, so `pcall`).
- [[DevEx and Cashing Out|DevEx]]: Developer Exchange: convert earned Robux to real currency.
- [[References/LihFolk/04 Data and Persistence/Open Cloud APIs|Open Cloud APIs]]: REST APIs at apis.roblox.com authenticated with API keys (`x-api-key`) or OAuth 2.0.
- [[Policy and Age Rules 2026|Policy and Compliance]]: `PolicyService:GetPolicyInfoForPlayerAsync` → e.g. `ArePaidRandomItemsRestricted`, `IsPaidItemTradingAllowed`, `AllowedExternalLinkReferences`.

## Adjacent Hubs
- [[MOC-Luau-Core]]
- [[MOC-Engine-DataModel]]
- [[MOC-Networking-Security]]
- [[MOC-UI-UX]]
- [[MOC-Toolchain-DevOps]]
- [[MOC-Game-Systems]]
- [[MOC-Performance]]
- [[MOC-Community-Resources]]
