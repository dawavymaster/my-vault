---
title: "Private servers priced for friends"
tags: [research, monetization, roblox, private-servers, social]
date: 2026-10-25
status: research-complete-implementation-false
---
# Private servers priced for friends

**Purpose.** Decide whether and how SMASH charges for private servers, which serve friend groups, content creators and practice.

## Mechanism
Roblox Private servers page:
- A private server is a subscription-style server whose owner chooses who can join. It can be free or cost a monthly Robux fee.
- Uses listed: playing with friends, gatherings (classes, parties), recording or streaming without strangers, gathering resources.
- The game must be public. Toggle in Creator Hub > Audience > Access Settings, with "Requires Robux" and a price.
- **Changing the price cancels all active subscriptions** (subscribers get a message).
- Roblox Plus subscribers get paid private servers free; the creator still earns up to 100 Robux per subscriber per month based on time spent.
- Players under 13 may be unable to join depending on privacy and parental settings.
- Paid access and private servers cannot be enabled together.
- Design for Roblox: don't make private servers prohibitively expensive, or friend groups stop playing together.
- Discovery: private-server co-play counts toward intentional co-play days.

## Application to Smash Universe
SMASH-specific uses:
- **Friend lobbies** for FFA among friends (with bots filling slots, or bots off).
- **Creators and streamers** recording without interruptions ([70](70%20Influencer%20and%20streamer%20readiness.md)).
- **Practice**: a calm place to learn a hero. Pair with a training dummy and ability timing display.
- **Community events** and small tournaments ([69](69%20Tournaments%20contests%20and%20prizes%20within%20Roblox%20rules.md)).
Pricing proposal: modest (low hundreds of Robux at most) or free; pick a price once and keep it, because every price change cancels subscriptions. Rewards should be reduced or disabled in private servers if farming is possible (for example, two friends trading KOs for Credits): the existing 20 s per killer/victim pair limit on KO rewards helps, but a private-server reward multiplier (for example 50%) or quest exclusion may be needed.

## Failure checklist
- [ ] Price changed repeatedly (cancels subscribers each time).
- [ ] Private servers become Credit farms.
- [ ] Private server settings (bots, map, round time) not available, so the feature adds little.
- [ ] Priced so high that friend groups don't use them.
- [ ] Under-13 join restrictions misread as a bug.

## Sources
- Roblox, Private servers: https://create.roblox.com/docs/production/monetization/private-servers. Read in full.
- Roblox, Design for Roblox (don't overprice private servers): https://create.roblox.com/docs/production/game-design/design-for-roblox. Read in full.
- Roblox, Discovery (co-play days include private servers): https://create.roblox.com/docs/discovery.
- Local: [Match flow](../../SMASH%20Systems/Match%20flow.md) (KO reward pair limit).

## Evidence limits
Whether SMASH has private servers enabled is unknown. Farming risk is reasoned, not observed.

## Next exercise
Write the private-server rules table: which rewards apply, which settings the owner of the server controls, and how bots behave.

Related: [Track L index](INDEX.md) · [47 Co-play](47%20Social%20features%20and%20co-play%20days.md) · [69 Tournaments](69%20Tournaments%20contests%20and%20prizes%20within%20Roblox%20rules.md) · [Quest rewards and unintended farming](../../Development%20Studies/Economy%20and%20progression/Quest%20rewards%20and%20unintended%20farming.md)
