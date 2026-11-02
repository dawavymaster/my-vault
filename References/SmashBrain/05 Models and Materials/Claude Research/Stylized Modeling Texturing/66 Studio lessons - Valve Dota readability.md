---
title: Studio lessons - Valve Dota readability
tags: [research, claude-campaign, track-o, studios, valve, dota, readability]
date: 2026-10-25
---
# Studio lessons - Valve Dota readability

## Purpose
Valve's Dota 2 workshop guides were the most complete official stylised-art sources found in this track. This note summarises them as one checklist and maps each principle to the SMASH note that applies it.

## Mechanism
Dota 2 is viewed from a high, distant camera, with many characters fighting and effects everywhere, which is close to a Roblox arena fighter's problem. Valve's guides (written for community item artists, read in full):

**Character Art Guide**
1. Silhouette identifiable at first glance; shows orientation; weapons have a unique read that complements the hero; rest areas with simple shapes balance complex areas.
2. Value matters more than colour; dark at the feet to light at the head draws the eye upward.
3. Value patterning: contrast blocks where interest is; each piece its own value; test values in game before colour.
4. No absolute black or white.
5. Colour: primary plus secondary and tertiary from a structured scheme; new colours only as blends; saturation low on large areas, high in tiny focal areas; no maxed RGB channels; avoid map-dominant colours.
6. Areas of rest and detail: detail is a small share, concentrated where it matters; detail too small for the camera is noise; low-contrast detail adds richness without distraction.
7. Evaluate in context: every map side, day and night, at each stage.
8. Directionality: head, weapon and facing must be instantly readable.
9. Game view takes priority over the loadout close-up, but both must be good.
10. Novelty is fine if balanced: push one aspect, keep others familiar.

**Color Texture Light Baking**: AO multiply about 80%; point-light map with clamped shadows in soft light; colour in overlay about 80%; lighten and darken duplicates to control highlights and shadows; crisp masked graphic patterns; final value-gradient and saturation pass.

## Application to Smash Universe
| Valve principle | SMASH note |
|---|---|
| Silhouette, directionality | [Silhouette-first blocking](19%20Silhouette-first%20blocking.md) |
| Value gradient and patterning | [Value structure for props and weapons](35%20Value%20structure%20for%20props%20and%20weapons.md) |
| Colour and saturation | [Colour palettes and saturation control](36%20Colour%20palettes%20and%20saturation%20control.md) |
| Rest and detail | [Shape language for hero props](20%20Shape%20language%20for%20hero%20props.md) |
| Light baking | [Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md) |
| Context evaluation | [Stylised asset review rubric](74%20Stylised%20asset%20review%20rubric.md) |
| Game view priority | [Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md) |

SMASH-specific translation of "evaluate in context": capture every prop in at least two arenas' lighting (bright Kahndaq day, a darker arena), at gameplay distance, in a 12-player busy frame if possible.

## Failure checklist
- [ ] Reviewed only in Blender renders.
- [ ] Reviewed only close up.
- [ ] Facing direction unclear on a weapon.
- [ ] Saturation spread evenly.

## Sources
- [official] Valve, Dota 2 Workshop: Character Art Guide, https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935 (redirected from support.steampowered.com/kb/9334-YDXV-8590). Read in full; the page body is embedded data, extracted locally.
- [official] Valve, Dota 2 Workshop: Color Texture Light Baking, https://help.steampowered.com/en/faqs/view/60E5-5E13-712C-5315 (redirected from kb/8700-SJKN-4322). Read in full.
- [lead] Polycount discussion of the vertical gradient technique (search summary), https://polycount.com/discussion/comment/1621599.

## Evidence limits
Valve's guides describe Dota's renderer and camera; their numeric opacity values are starting points for Roblox, not proven settings.

## Next exercise
Apply the ten-point list as a scored review to the next prop delivered and record which points failed.

Related: [Track O index](INDEX.md) · [Studio lessons - Blizzard and Overwatch](62%20Studio%20lessons%20-%20Blizzard%20and%20Overwatch.md) · [Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md) · [Stylised asset review rubric](74%20Stylised%20asset%20review%20rubric.md)
