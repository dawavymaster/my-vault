---
title: Visual impact must equal gameplay impact
tags: [vfx, principles, readability, riot, gameplay]
date: 2026-10-25
---
# Visual impact must equal gameplay impact

## Purpose
Use this as the first filter for any SMASH effect. Before choosing emitters, decide how much gameplay weight the move carries, then cap the effect's size, brightness and duration to match. This keeps an M1 from looking like an ultimate and keeps a crowded fight readable.

## Mechanism (own words)
Riot's League VFX style guide sets four goals: gameplay clarity, low clutter, champion theme, and surprise. It reaches them through five levers: gameplay, value, colour, shape and timing. The core rule is proportionality: the strongest visual signal goes to whatever changes the fight most. Riot's later VFX-update work ranks readability above theme. When a spell's visuals don't match its hitbox, the indicator is fixed first and decoration comes second.

For SMASH this becomes a **scale-of-importance ladder**. Each tier has a ceiling, not a target:

| Tier | Example | Max screen coverage at gameplay camera | Peak value spike | Total duration |
|---|---|---|---|---|
| T0 ambient | idle aura flicker, footstep dust | < 3% | none | continuous, faint |
| T1 light hit | M1 jab | < 6% | 1 small core flash | 0.15-0.35 s |
| T2 heavy / ability | haymaker, Q dash, beam | < 15% | 1 core + ring | 0.35-0.8 s |
| T3 control (G) | stun/knockdown move | < 20% plus a clear ground read | strong, but the telegraph must read first | 0.5-1.2 s |
| T4 ultimate / cutscene | cinematic finisher | can own the frame | several, staged | as directed |

The percentages are a proposed starting budget for testing, not Riot numbers.

## Roblox recipe
1. Write a one-line **read**: "where the hit landed", "which way the beam goes", "when the charge releases".
2. Pick the tier and set emitter ceilings from the table. Total `Emit()` counts across all layers stay around 20-40 particles for T1 and 60-120 for T2. T4 is directed per shot.
3. Give exactly one layer the **primary** job: highest value, sharpest silhouette, opaque core. Every other layer is secondary, with `Transparency` starting at 0.3 or more, lower `Brightness` and softer textures.
4. Make the gameplay cue survive the reduced tier (see [performance budget](25%20Performance%20budget%20and%20mobile%20limits.md)).

## Failure checklist
- An M1 spark is as large as a heavy hit's ring.
- The decorative layer (embers, motes) is brighter than the contact core.
- A T3 control move lands with no readable ground telegraph first.
- Effects last past the recovery frames and hide the next attack.
- In Gotham scenes, the effect makes the character itself glow (owner rule 2026-10-10: characters must not glow in Gotham).

## Sources
- [VFX Apprentice: 10 design tips from the League VFX style guide](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read in full; primary/secondary split, scale of importance, duration rule. The original Riot Nexus page (nexus.leagueoflegends.com/en-us/2017/10/dev-leagues-vfx-style-guide) now redirects. Its four goals and five levers come from a search-result summary.
- [League dev: behind the scenes of VFX updates](https://www.leagueoflegends.com/en-au/news/dev/dev-behind-the-scenes-of-vfx-updates/): read; readability over theme, hitbox accuracy first.
- [Riot portfolio and reel suggestions](https://www.riotgames.com/en/portfolio-and-reel-suggestions): read; shape, value, colour and timing, with gameplay information as the main read.

## Evidence limits
This uses a secondary summary of the Riot guide, not the original page. The tier percentages and particle counts are original proposals that still need measuring in SMASH.

## Next test
Capture the same 4-player brawl at gameplay camera height with only T1 effects, then add one T2. Measure each effect's screen coverage from frame grabs. Can a viewer still name the attacker and the target at 0.5x speed?

Related: [Track index](INDEX.md) · [Value and colour hierarchy](04%20Value%20and%20colour%20hierarchy.md) · [Gameplay restraint versus cinematic excess](05%20Gameplay%20restraint%20versus%20cinematic%20excess.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
