---
title: "Pack luck, pity and per-player odds"
tags: [research, monetization, policy, paid-random-items, odds]
date: 2026-10-25
status: research-complete-implementation-false
priority: high
---
# Pack luck, pity and per-player odds

**Purpose.** Set rules for anything that changes a player's pack odds (admin luck, pity counters, luck boosts, event rate-ups), because Roblox treats these as regulated probability modifiers and players treat hidden ones as cheating.

## Mechanism
Roblox's paid random items policy lists **probability modifier items** (luck boosts, pity systems, enhanced drops, rate-up scrolls) as covered items. Requirements:
- Explain the numerical effect **before** purchase.
- While a modifier is active, the **displayed odds must update** to show the player's true odds.
- If a player can only receive an outcome once, recompute the remaining odds for that player.
Community Standards add that paid items affecting odds must be clearly explained before purchase.

The U.S. FTC's 2025 settlement with Genshin Impact's publisher (Cognosphere/HoYoverse, $20 million) alleged players were misled about the real odds of top prizes and about real costs, and the order requires odds disclosure; FTC guidance tells businesses to be truthful about how likely players are to win top prizes.

## Application to Smash Universe
Vault facts ([Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md)): an admin panel (F8) has a **PACK LUCK** slider from 1x to 10x per selected player, stored as a server-only attribute that resets on rejoin. `Shop192.Roll(rng, luck)` multiplies each rarer tier's weight by luck^tier; the note records that at 10x Mythical becomes about 72% and Legendary about 19%. Mega Pack odds ignore luck.

Risks:
- If packs are paid random items ([51](51%20Character%20Pack%20paid%20random%20item%20audit.md)), applying luck to a **public** player while the pack card still shows 3% Mythical means the displayed odds are false for that player. That conflicts with the "update displayed odds" requirement.
- Even used kindly (a giveaway), hidden luck creates unequal odds among paying players and undermines trust if discovered.

Proposed rules (owner decision):
1. Pack luck is **staff/testing only**: allow it only for staff UserIds, or only when the Credits spent were granted by admins, never on purchasable-Credit opens by public players.
2. If any visible luck mechanic is ever sold or awarded (event rate-up, a "lucky pack"), show the modified percentages on the card while active.
3. **Pity**, if added: a published rule like "a Legendary or better is guaranteed within 15 packs", with a visible counter. Pity is player-friendly and allowed, provided the numbers are shown.
4. Any giveaway should grant a specific hero directly, not boost hidden odds.

## Failure checklist
- [ ] Luck slider usable on public players for paid-currency packs.
- [ ] Pack card odds do not change when luck is active.
- [ ] A pity system exists but its counter is hidden.
- [ ] Event rate-up advertised without exact numbers.
- [ ] Staff testing results (with luck) mixed into pack analytics.

## Sources
- Roblox, Paid random items policy (probability modifiers; dynamic odds; one-time outcomes): https://create.roblox.com/docs/production/monetization/paid-random-items (summary of full page).
- Roblox Community Standards, Paid Random Items: https://about.roblox.com/community-standards. Read.
- FTC business guidance blog on the HoYoverse settlement: https://ftc.gov/business-guidance/blog/2025/01/level-tips-businesses-ftcs-settlement-genshin-impact-developer-hoyoverse (summary).
- Coverage of the settlement terms: https://www.videogameschronicle.com/news/genshin-impact-maker-fined-20m-over-deceptive-loot-boxes-and-child-privacy-violation (news; lead).
- Local: [Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md), [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md).

## Evidence limits
How and whether the luck slider has been used on public players is unknown. The 72%/19% figures come from the vault note and may reflect older base odds; with the current 50/25/14/8/3 weights the arithmetic at 10x gives about 76% Mythical and 20% Legendary. Not legal advice.

## Next exercise
Add a line to [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md) proposing that PACK LUCK be restricted to staff or admin-granted Credits, pending owner decision.

Related: [Track L index](INDEX.md) · [51 Pack audit](51%20Character%20Pack%20paid%20random%20item%20audit.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md) · [Individual reward odds and actual outcomes](../../Development%20Studies/Economy%20and%20progression/Individual%20reward%20odds%20and%20actual%20outcomes.md)
