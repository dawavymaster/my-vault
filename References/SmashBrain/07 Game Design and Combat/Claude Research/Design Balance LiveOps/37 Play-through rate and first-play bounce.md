---
title: "Play-through rate and first-play bounce"
tags: [research, roblox, discovery, onboarding, retention]
date: 2026-10-25
status: research-complete-implementation-false
---
# Play-through rate and first-play bounce

**Purpose.** Attack the two most important Roblox recommendation signals SMASH controls directly: whether people click the tile, and whether they stay past the first two or three minutes.

## Mechanism
- **Play-through rate (PTR)**: the share of users who play after seeing the game in Recommended for You. Driven by icon, thumbnail, title and accurate genre. Roblox notes PTR often dips temporarily when impressions grow, as the system shows the game to less-matched users.
- **First-play bounce rate**: the share of organic RFY users who leave after a short first session; measured around a 61-180 s average window. High bounce says players are not finding enough early.
- Roblox Engagement docs add the **New User First Session Retention** chart: how many new users are still playing X minutes after joining, compared with the previous period, useful for spotting onboarding regressions after an update.

## Application to Smash Universe
SMASH's 61-180 s window covers: loading (about 6 s in a Studio test, [Public release](../../SMASH%20Systems/Public%20release.md)), lobby, hero pick, waiting for the countdown and map vote (15 s + 10 s, [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)), and the start of the first round. Risks inside that window:
- **Waiting with nothing to do.** If a round is mid-way, can a new player late-join quickly (late join exists for FFA)? If between rounds, is there something to hit in the lobby?
- **Hero choice paralysis or lock confusion.** 57 of 60 heroes show as locked with "Pull it from a Character Pack". Make the three free picks obvious and fast.
- **Performance on mobile.** Most Roblox players are on mobile; a slow-loading arena on a phone raises bounce.
- **Mismatch with thumbnail.** If thumbnails show cinematic ultimates but the first minute is waiting in a lobby, expectations break.

Targets (proposal): first input to a fight within 45 s of the loading screen ending; first landed hit within 60 s; check the New User First Session Retention chart after every update.

## Failure checklist
- [ ] New players spend the 61-180 s window in menus or a countdown.
- [ ] The lobby has nothing interactive while waiting.
- [ ] Locked heroes dominate the first screen.
- [ ] A content update adds a step to the first session and nobody checks the first-session chart.
- [ ] Thumbnails promise something the first minute doesn't deliver.

## Sources
- Roblox, Discovery (PTR and first-play bounce definitions; 61-180 s window): https://create.roblox.com/docs/discovery. Read in full.
- Roblox, Discovery FAQ (PTR dips with growth; signals are first-session for RFY users): https://create.roblox.com/docs/discovery-faq. Read in full.
- Roblox, Engagement (new user first session retention chart): https://create.roblox.com/docs/production/analytics/engagement. Read in full.
- Local: [Loading screen](../../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md), [Match flow](../../SMASH%20Systems/Match%20flow.md), [Round phases as player promises](../../Development%20Studies/Game%20design/Round%20phases%20as%20player%20promises.md).

## Evidence limits
No SMASH bounce or PTR numbers were viewed. Lobby interactivity and real time-to-first-fight were not measured.

## Next exercise
Script a timed walkthrough of a fresh join (published test) and annotate every second between loading end and first landed hit.

Related: [Track L index](INDEX.md) · [36 Recommendations](36%20How%20Roblox%20recommendations%20rank%20a%20game.md) · [30 First five minutes](30%20First%20five%20minutes%20onboarding%20for%20a%20fighter.md) · [38 Thumbnails](38%20Thumbnails%20icons%20and%20video%20that%20match%20the%20game.md)
