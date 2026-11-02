---
title: "Power creep and the new-hero launch window"
tags: [research, design, roster, power-creep, monetization]
date: 2026-10-25
status: research-complete-implementation-false
---
# Power creep and the new-hero launch window

**Purpose.** Release new SMASH heroes that excite players without each one being stronger than the last, which slowly obsoletes the roster and makes power feel purchasable.

## Mechanism
**Power creep** is the drift where each new release outperforms older content. In live-service games that sell new characters, commentators describe it as a structural pressure, not an accident: new units have to be desirable, and "stronger" is the cheapest way to be desirable. Its cost is that older characters become obsolete, earlier purchases lose value and balance work turns into a treadmill. Counter-examples cited include buffing old characters to the new standard (reported for Honkai: Star Rail) and keeping launch-era characters viable for years.

Fighting-game practice offers a structural alternative: new characters are interesting through **new design space** ([16](16%20Exploring%20design%20space%20across%20many%20kits.md)), not higher numbers, and the target power is the *current top tier*, not above it ([09](09%20Why%20tier%20lists%20form%20and%20how%20to%20manage%20them.md)). Pardo's "start strong, then trim" advice ([11](11%20Nerf%20psychology%20and%20buff-first%20tuning.md)) conflicts with paid releases, so the trimming has to happen before money changes hands.

## Application to Smash Universe
SMASH sells hero access through Character Packs bought with Credits, and Credits can be bought with Robux ([Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)). So a strong new rare hero reads as pay-to-win. Proposed launch rules:
1. **Free trial window**: a new hero is playable by everyone for its first weekend (or in bot-only rounds) before it enters packs. Balance data arrives before anyone pays.
2. **Launch at top-tier level, not above.** Check with a bot gauntlet ([17](17%20Roster%20size%20and%20matchup%20math.md)).
3. **First balance minor two weeks after release** targets the new hero first.
4. **Raise old heroes, don't only add new ones.** Every content update includes one or two older heroes brought up to the current standard (fresh VFX pass or kit tweak), which also gives returning players news.
5. **Rarity never signals power** ([29](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md)).

## Failure checklist
- [ ] Each new hero's damage per second exceeds the previous release's.
- [ ] A new Mythical tops results for weeks while only pack-pullers own it.
- [ ] Old heroes never get attention after release.
- [ ] New heroes released straight into packs with no free trial or data.
- [ ] "New = strong" becomes what players expect, so a fair release feels disappointing.

## Sources
- HostedGG, "Gacha powercreep panic" (power creep as a monetisation pressure): https://hostedgg.com/blog/gacha-powercreep-panic (commentary; lead).
- HellHades, "Power creep in Godforge" (power creep helps new players catch up but can obsolete content): https://hellhades.com/godforge/news/power-creep-in-godforge/ (commentary; lead).
- Push Square, Honkai: Star Rail may buff older characters: https://www.pushsquare.com/news/2025/02/honkai-star-rail-may-be-planning-to-buff-older-characters-in-upcoming-ps5-update (news; lead).
- Sirlin Part 3 (top tier as target power level): https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness.
- Local: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md).

## Evidence limits
The power-creep sources are commentary and fan sites, not developer-authored studies; I did not find a primary developer article in this session. The free-trial rule is a proposal.

## Next exercise
Pick the next hero queued for release and write its launch plan with the five rules, including the bot-gauntlet pass criteria.

Related: [Track L index](INDEX.md) · [29 Rarity](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md) · [35 Unlock pacing](35%20Hero%20unlock%20pacing%20and%20the%20free%20roster.md) · [Mastery progression without combat inflation](../../Development%20Studies/Economy%20and%20progression/Mastery%20progression%20without%20combat%20inflation.md)
