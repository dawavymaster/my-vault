---
title: "Subscriptions and VIP without pay-to-win"
tags: [research, monetization, roblox, subscriptions, vip]
date: 2026-10-25
status: research-complete-implementation-false
---
# Subscriptions and VIP without pay-to-win

**Purpose.** Shape any SMASH VIP or monthly subscription so it delivers clear, honest value without touching fight outcomes.

## Mechanism
Roblox Subscriptions (technical page) and Subscription design:
- Auto-renewing monthly benefits, priced in Robux (49 R$ or more; regional pricing always on) or local currency ($2.99, $4.99, $7.99, $9.99, $14.99; needs ID or phone verification; not available in some countries; web and app stores only). Payout 70% for Robux; for local currency 70% in month one then 100%.
- Subscriptions in one game can all be owned together; mutually exclusive tiers (Bronze/Silver/Gold) are not supported.
- **Guidelines**: clear distinguishable names with price and duration shown; same benefits on every platform; benefits honoured for the full term, never silently revoked; no directing users to buy elsewhere; no extra requirements after payment (like social posts). Battle passes may be sold as subscriptions. Scams or misleading offers get the game taken down.
- `PolicyService` has `IsEligibleToPurchaseSubscription`; check it before offering.
- **Design principles**: value must be obvious; trust comes from delivering promised content on time. Make it valuable, informative, diverse, consistent, progressive (fits each player's stage) and engaging. Use cases: bundles (currency or item packs, monthly), memberships/VIP, season passes. For currency subscriptions, compare value against existing Robux packs. Over-relying on durable items forces constant new content.

## Application to Smash Universe
The owner already flagged a VIP ACTIVE pill and [VIP] tag as "AI-look" UI to redesign ([Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)), so some VIP concept exists. Proposed VIP contents (all combat-neutral):
- monthly Credits drip (priced to be slightly better value than the Robux credit packs);
- a VIP-only cosmetic each month (banner, emote, victory pose), kept after the subscription ends if earned;
- cosmetic name colour in the TAB list and chat;
- a bonus daily quest slot (more Credits, same objectives) rather than XP multipliers that speed progression far past free players.
Never: extra damage, health, cooldown reduction, better pack odds, priority matchmaking against weaker players.
Use a subscription rather than a pass if the value is monthly; use a pass if it is a one-time permanent perk.

## Failure checklist
- [ ] VIP includes pack luck or better odds (also a paid random item modifier, [52](52%20Pack%20luck%20pity%20and%20per-player%20odds.md)).
- [ ] Benefits differ on mobile vs PC.
- [ ] Monthly content promised but not delivered.
- [ ] Tiered mutually exclusive VIP levels planned (not supported).
- [ ] Eligibility not checked before showing the offer.

## Sources
- Roblox, Subscriptions: https://create.roblox.com/docs/production/monetization/subscriptions. Guidelines, pricing table and creation steps read.
- Roblox, Subscription design: https://create.roblox.com/docs/production/game-design/subscription-design. Read in full.
- Roblox, PolicyService (IsEligibleToPurchaseSubscription): https://create.roblox.com/docs/reference/engine/classes/PolicyService.
- Local: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Cosmetic value without competitive pressure](../../Development%20Studies/Economy%20and%20progression/Cosmetic%20value%20without%20competitive%20pressure.md).

## Evidence limits
The current VIP's actual benefits were not read from code.

## Next exercise
Read the current VIP implementation (read-only) and list each benefit as combat-neutral or not.

Related: [Track L index](INDEX.md) · [54 Passes and products](54%20Passes%20and%20developer%20products%20for%20a%20fighter.md) · [56 Season pass](56%20Season%20pass%20design%20for%20SMASH.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md)
