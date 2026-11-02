---
title: "Untitled Boxing Game: duel boxing lessons"
tags: [research, battlegrounds, genre, ubg, duel, perfect-dodge, styles, contrast]
date: 2026-10-25
---
# Untitled Boxing Game: duel boxing lessons

**Purpose.** Extract what a small, stable 1v1 boxing game does with very few buttons, which matters for SMASH's Duels mode and for M1 depth. Read this when designing duels or a light/heavy attack split.

## Mechanism, in my words (fan wiki and Roblox page; the wiki is thin)
- **Controls (Roblox page):** Space dash, F block, M1 light punch, M2 heavy punch, M2 + M1 feint. Nothing else, plus a style-specific ultimate.
- **Light vs heavy:** M1s are fast with decent damage; M2s are heavier and slower; both fill the ultimate gauge. Some styles' heavies break guards in 3-4 hits (Smash style), some come only from one side (Counter style's M2 "always comes from the right").
- **Block:** reduces damage, can break, and varies by style ("some styles have bad blocks").
- **Directional perfect dodge:** dash left or right toward the side the punch comes from to "perfect dodge"; front and back dashes can't perfect dodge (one style is an exception). So each punch has a readable side, and the defender must read it.
- **Ultimate:** a single blockable finisher worth 55-100 % damage, usable once or twice per fight.
- **Styles:** 18 fighting styles (inspired by boxing anime characters) with different M1/M2 speed, guards, dashes and ultimates, obtained by spins with rarity tiers. The wiki says rarer isn't automatically stronger (TheSpike agrees). The wiki's odds don't add up (67/27/9/1).
- **Stability:** about 13.5 K concurrent players, 1.48 B visits, 87 % approval, 22-player servers (platform data). Monetisation is spins, slots, sounds, "Knockdown Outfits" and a "Dual Gloves" pass.

## Lessons for SMASH
1. **Directional attacks + directional dodges** create deep reads with two buttons. SMASH M1 animations already alternate arms; if hit 2 and hit 3 visibly come from left and right, a Q dash to the correct side could earn a "perfect dodge" bonus (e.g. refund half the Q cooldown). No stun, so it fits the rules.
2. **A blockable, once-per-fight ultimate** is the duel version of SMASH's G and works well in 1v1. SMASH Duels already uses bar-based supers.
3. **Style identity through small number changes** (M1 speed, guard strength, dash quality) is cheap variety, relevant for how SMASH tunes 60 heroes' basic M1s.
4. **Feint as a two-button chord** (M2 + M1) avoids a dedicated key.

## Failure checklist
- [ ] Directional tells exist in code but the animation doesn't show the side clearly.
- [ ] A perfect-dodge bonus becomes mandatory for survival.
- [ ] Gacha odds displayed in game are wrong or don't sum to 100 %.
- [ ] Style or hero rarity implies power.

## Sources
- UBG Roblox page and controls (platform data): https://www.roblox.com/games/13621938427
- UBG fan wiki: controls, Block, Dash, M1, M2, Perfect dodges, Styles, Ultimate, Counter, Kimura, Smash: https://untitledboxinggame.fandom.com/wiki/Perfect_dodges , https://untitledboxinggame.fandom.com/wiki/Styles , https://untitledboxinggame.fandom.com/wiki/Smash
- TheSpike description of UBG: https://www.thespike.gg/roblox/best-roblox-games/best-fighting-games
- UBG game passes (platform data): see [09](09%20Matrix%20-%20monetisation.md)
- SMASH: [Duels](../../SMASH%20Systems/Duels.md)

## Evidence limits
The UBG fan wiki is small and informal; mechanics weren't observed.

## Next exercise
Check SMASH's M1 animations for the 3 Common heroes: does each hit visibly come from a side? Mark left/right/centre per hit as the first step toward a perfect-dodge rule.

Related: [Track G index](INDEX.md) · [19 Side and back dash](19%20Side%20and%20back%20dash%20as%20the%20evasive%20verb.md) · [52 Duels](52%20Ranked%20duels%20and%20binding%20vows.md) · [28 Feints](28%20Feints%20and%20cancels.md)
