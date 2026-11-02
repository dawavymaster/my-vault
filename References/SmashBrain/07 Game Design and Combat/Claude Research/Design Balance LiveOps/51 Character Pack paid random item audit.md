---
title: "Character Pack paid random item audit"
tags: [research, monetization, policy, paid-random-items, compliance]
date: 2026-10-25
status: research-complete-implementation-false
priority: high
---
# Character Pack paid random item audit

**Purpose.** Check SMASH's Character Packs against Roblox's paid random item rules, because the vault shows packs bought with Credits and Credits sold for Robux. This is the highest-risk monetisation question in the game. This note deepens the shorter [existing note](../../Development%20Studies/Economy%20and%20progression/Paid%20random%20rewards%20and%20eligibility%20boundaries.md) with the full current rules and a concrete checklist.

## Mechanism
Roblox's Paid random items policy (Creator Hub) and Community Standards (Roblox Economy section):
- **Definition**: a random item is "paid" if obtained with Robux **directly or indirectly**, including with in-game currency bought with Robux. Covered types: capsules (packs, eggs, chests), enhancement items, combination items, and probability modifiers (luck boosts, pity systems, rate-ups).
- **Bundles**: putting a random item inside a paid pack or transaction makes the whole bundle a paid random item.
- **Odds disclosure before purchase**: all possible outcomes with actual numeric odds as percentages totalling 100% (rounding allowed with a disclaimer; shared odds can be stated once). For indirect purchases, show odds before the in-game currency is spent on the random outcome. If there are too many outcomes for the main view, a clickable list labelled with a word like "Info" or "Details"; a bare (i) icon is not enough.
- **One-time outcomes**: if a player can only own one of an outcome, update the remaining odds for that player.
- **Every outcome must give some benefit**; no outcome may simply lose the payment.
- **Ineligible users**: call `PolicyService:GetPolicyInfoForPlayerAsync()`; if `ArePaidRandomItemsRestricted` is true, the player must not interact with paid random generators. Allowed treatments: an unpaid earnable path; a predetermined disclosed order; guaranteed direct purchase priced by expected value; hiding the item with direct alternatives; blocking with an error; or removing the player from those parts of the game.
- **Exception**: random rewards earned without Robux or currency (a free quest pack) need no disclosure.
- **Trading**: if paid random outcomes can be traded, respect `IsPaidItemTradingAllowed`.
- **Maturity questionnaire**: disclose paid random items and whether the game respects the policy API ([49](49%20Content%20maturity%20labels%20and%20audience%20reach.md)).
- Promoted passes on the Buy Robux page and rewarded-ad rewards cannot be random items.

## Application to Smash Universe
Facts from the vault ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md), [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md)):
- Character Pack: 1,750 Credits, odds Common 50 / Uncommon 25 / Rare 14 / Legendary 8 / Mythical 3; duplicates refund 150; the pack card shows an odds bar with coloured labels.
- Credits are sold for Robux (2,500 for 99 R$ up to 32,000 for 999 R$; developer products noted as possibly not yet created). Once those products are live, **Character Packs are paid random items** under Roblox's definition, even for players who only use earned Credits, because the generator accepts purchasable currency.
- Weekly Mega Pack from quests is a free reward (no disclosure required), but disclosing anyway is good practice.
- An admin **PACK LUCK** slider (1x-10x) changes a selected player's odds (see [52](52%20Pack%20luck%20pity%20and%20per-player%20odds.md)).

Audit checklist:
1. Odds shown as **numbers** (not only a coloured bar), percentages totalling 100%, visible **before** Credits are spent, with a "Details" list of every hero in each rarity tier.
2. Per-player odds recalculated if duplicates are impossible or handled; currently duplicates are possible (refund 150), so tier odds hold, but within-tier hero odds should be listed.
3. Every outcome benefits: Common pulls refund 150 Credits (a benefit). Keep it.
4. `ArePaidRandomItemsRestricted` checked server-side on join and before every open; restricted players get a deterministic alternative (direct purchase at EV price, [53](53%20Direct%20purchase%20priced%20by%20expected%20value.md)) or the button is hidden with a neutral message. A failed policy lookup should default to restricted (conservative proposal, as the existing note recommends).
5. All entry points covered: shop button, any saved packs, staff tools, direct remote calls.
6. Questionnaire answer updated.
7. Pack luck slider never applied to public players without the displayed odds updating.

## Failure checklist
- [ ] Odds shown only as a bar without numbers.
- [ ] Odds shown after the Credits are taken.
- [ ] No PolicyService check, or check only on the client.
- [ ] Hidden per-player luck changes.
- [ ] Restricted players see an error that implies wrongdoing.

## Sources
- Roblox, Paid random items policy guidelines: https://create.roblox.com/docs/production/monetization/paid-random-items (read via summary of the full page).
- Roblox Community Standards, Roblox Economy > Paid Random Items: https://about.roblox.com/community-standards. Section read in full.
- Roblox, PolicyService (fields table, including ArePaidRandomItemsRestricted and IsPaidItemTradingAllowed): https://create.roblox.com/docs/reference/engine/classes/PolicyService. Fields table read.
- Roblox, Content maturity (paid random items descriptor): https://create.roblox.com/docs/production/promotion/content-maturity. Read.
- Roblox, Passes (promoted passes cannot grant paid random items): https://create.roblox.com/docs/production/monetization/passes. Read.
- Local: as listed above.

## Evidence limits
This audit is based on vault notes, not on reading the live Shop192 or Economy code; current code may differ. Whether the Robux developer products are live was not verified. Not legal advice.

## Next exercise
In an authorised read-only session, open `Shop192` and the pack UI and tick items 1-7 with evidence (screenshots or line references). File any failures in [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md).

Related: [Track L index](INDEX.md) · [52 Pack luck](52%20Pack%20luck%20pity%20and%20per-player%20odds.md) · [53 EV pricing](53%20Direct%20purchase%20priced%20by%20expected%20value.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md) · [Individual reward odds and actual outcomes](../../Development%20Studies/Economy%20and%20progression/Individual%20reward%20odds%20and%20actual%20outcomes.md)
