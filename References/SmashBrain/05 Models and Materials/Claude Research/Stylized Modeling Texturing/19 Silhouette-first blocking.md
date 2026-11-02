---
title: Silhouette-first blocking
tags: [research, claude-campaign, track-o, modeling, silhouette, blockout, craft]
date: 2026-10-25
---
# Silhouette-first blocking

## Purpose
A fixed order for building any prop: get the readable outline right with primitives before any detail, bevel or texture. This is the step Claude most often skips, jumping straight to detailed geometry.

## Mechanism
Every stylised studio source read for this track starts in the same place. Valve's Dota guide says a hero must be identifiable at first glance from silhouette, and weapons need their own read while complementing the character. Blizzard's art philosophy lists strong silhouettes as a core pillar. Overwatch checked whether a new hero's outline was too close to an existing one. Riot's Valorant art director says you should know what a character does on sight. The 80.lv artists all block out first: Shedu sets scale with a human-sized cube and roughs in proportions; Paauwe identifies which details define the silhouette in the game view before modelling; Rodrigues checks silhouette readability at a distance during blockout.

Why it works: the eye reads outline and big value shapes first (see [Value structure for props and weapons](35%20Value%20structure%20for%20props%20and%20weapons.md)). Detail only adds information once the outline is already correct. Fixing proportions after bevels and UVs costs many times more.

## Application to Smash Universe
**Blocking procedure (Blender, primitives only):**
1. Load the R6 proxy and the orthographic reference boards ([Orthographic reference boards in Blender](59%20Orthographic%20reference%20boards%20in%20Blender.md)).
2. Build the prop from 3 to 8 primitives: boxes, cylinders (8 to 12 sides is enough here), spheres. No bevels, no modifiers except Mirror.
3. Render a pure black silhouette (emission black material, white world) from front, side, three-quarter and the gameplay camera (about 12 to 20 studs behind and above a character).
4. Test: shrink the render to 64 px tall. Can you still name the object and tell which way it points? Directionality matters for weapons in a fighter (Valve stresses being able to read facing).
5. Compare to the reference with the toolkit's mask overlap ([SmashProductionToolkit](../../../../Blender/SmashProductionToolkit/README.md)), but remember a perfect front mask can hide wrong depth ([01 A perfect front silhouette can hide a broken model](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md)).
6. Only when the blockout passes: secondary shapes (grooves, rims, straps), then bevels, then UVs, then texture.

**SMASH-specific silhouette tests**
- Mjolnir must read as a short-handled hammer with a heavy brick head, not a mallet or a sledgehammer. Measure the head-length to handle-length ratio from the chosen reference instead of guessing ([Recipe - Mjolnir](45%20Recipe%20-%20Mjolnir.md)).
- Cap's round shield must read as concentric rings even in silhouette from 3/4: the rim lip should break the outline slightly.
- A held weapon must not merge into the R6 arm silhouette; check the idle pose.

## Failure checklist
- [ ] Bevels or UVs exist before the silhouette render passed.
- [ ] Only the front view checked.
- [ ] No gameplay-camera render.
- [ ] Silhouette depends on thin parts that RenderFidelity drops at range.
- [ ] Detail added to "fix" a wrong proportion.

## Sources
- [official] Valve, Dota 2 Workshop Character Art Guide, https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read in full (page body extracted from embedded data): silhouette, directionality.
- [secondary] 80.lv, Blizzard art philosophy in Diablo III, https://80.lv/articles/blizzard-art-philosophy-in-diablo-iii/. Read via fetch.
- [secondary] Cook and Becker, Designing Overwatch, https://www.cookandbecker.com/en/article/378/designing-overwatch.html. Read via fetch.
- [secondary] Inverse, Valorant art interview with Moby Francke, https://inverse.com/gaming/valorant-art-style-interview-moby-francke. Read via fetch.
- [lead] 80.lv interviews: Shedu (Toro & Spirits), Paauwe (Warhammer sword), Rodrigues (coffin). URLs in [Artist workflow patterns from 80.lv](67%20Artist%20workflow%20patterns%20from%2080.lv.md). Read via fetch.

## Evidence limits
The 64 px test and camera distances are original proposals, not studio-published numbers.

## Next exercise
Block out Mjolnir from the base-costume reference in primitives only and submit the four silhouette renders for review before any detailing.

Related: [Track O index](INDEX.md) · [Shape language for hero props](20%20Shape%20language%20for%20hero%20props.md) · [Reference-matching protocol for props](58%20Reference-matching%20protocol%20for%20props.md) · [Silhouette and primary read](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/03%20Silhouette%20and%20primary%20read.md)
