---
title: "Rewarded video ads: fit and limits"
tags: [research, monetization, roblox, ads]
date: 2026-10-25
status: research-complete-implementation-false
---
# Rewarded video ads: fit and limits

**Purpose.** Decide whether Roblox's rewarded video ads suit SMASH and, if so, where they can sit without hurting fights or players.

## Mechanism
Roblox Rewarded video ads:
- Full-screen, click-to-play videos of 6-30 s; the player receives a reward after finishing.
- Eligibility: creator 13+, ID-verified account, public game with at least 2,000 unique visitors per month. Enabled in Creator Hub (Serving toggle).
- Rewards **must be developer products** (not Robux) and **cannot be randomised items**. Recommended value about 3-10 Robux equivalent (boosters, currency, extra lives, temporary perks).
- Placement guidance: high-traffic places like lobbies and menus; natural breaks (after a level, before a challenge, when out of lives); 1-2 click access; clear call to action; clearly disclose it's an ad and what the reward is.
- Ads must not harm the player's character (pause damage or show only in safe zones). `AdService:GetAdAvailabilityNowAsync()` is called right before showing the button, and several ineligibility results exist (player, device, publisher, experience).
- Community Standards' advertising rules: ads may not be personalised for users under 18; third-party ad calls are not allowed outside Roblox systems.

## Application to Smash Universe
Possible fit:
- **Lobby only**: a "watch a short ad for +150 Credits" button on the results screen or lobby, a few times a day. Value scale: 150 Credits is about 6 R$ at the base credit-pack rate, inside Roblox's 3-10 R$ guidance.
- Reward a **developer product** that grants Credits, never a pack (packs are random).
- Never during a round, never as "watch to revive".
Concerns: 2,000 monthly unique visitors needed; ads may annoy the core audience; and Credits from ads feed the pack economy, so count them as a source in economy events ([43](43%20Economy%20events%20for%20Credits%20sources%20and%20sinks.md)). Treat as optional, after retention is healthy.

## Failure checklist
- [ ] Ad rewards a Character Pack.
- [ ] Ad button available mid-round.
- [ ] Reward far above 10 R$ value, undercutting the credit packs.
- [ ] Ad availability checked once at join (stale).
- [ ] Ads shown without clear labelling.

## Sources
- Roblox, Rewarded video ads: https://create.roblox.com/docs/production/promotion/rewarded-video-ads. Guidance, eligibility and client-side sections read.
- Roblox Community Standards (Advertising, Advertising Integrations): https://about.roblox.com/community-standards. Read.
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md).

## Evidence limits
Ad earnings (EPM) for SMASH's audience are unknown. Server-side implementation details were not read in full.

## Next exercise
Estimate monthly unique visitors from Creator Analytics to see whether SMASH is eligible at all before any design work.

Related: [Track L index](INDEX.md) · [54 Passes and products](54%20Passes%20and%20developer%20products%20for%20a%20fighter.md) · [60 Dark patterns](60%20Dark%20patterns%20to%20refuse.md) · [46 DevEx](46%20DevEx%20earned%20Robux%20and%20revenue%20planning.md)
