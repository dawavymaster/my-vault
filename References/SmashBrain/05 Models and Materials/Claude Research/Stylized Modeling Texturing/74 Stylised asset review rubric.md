---
title: Stylised asset review rubric
tags: [research, claude-campaign, track-o, review, rubric, qa, deliverable]
date: 2026-10-25
---
# Stylised asset review rubric

## Purpose
A scored rubric for reviewing a stylised SMASH asset from renders and captures, so reviews name concrete defects rather than adjectives. Use it for self-review before handing over and for independent reviewers (prompt P7 in note 73).

## Mechanism
Each criterion comes from a source read in this track: Valve's readability principles, Blizzard/Riot readability-first direction, Polycount topology and UV practice, Roblox specs, and the owner's dated rules. Scores: 0 = fails, 1 = acceptable with listed fixes, 2 = good. A hard fail (H) blocks acceptance regardless of total. Reviewers must state which views they actually saw; missing views score as unverified, not as pass.

## Application to Smash Universe
**Required evidence**: reference images; ratio table with measured values; silhouette renders (front, side, 3/4, gameplay camera, 64 px); finished renders with backface culling; greyscale capture at gameplay distance; colour capture; manifest with tris; Studio capture in arena lighting when an import happened.

| # | Criterion | 0 / 1 / 2 | Hard fail |
|---|---|---|---|
| 1 | Identity: chosen version's identity features present (outline, proportions, colour blocking, emblem shape) | | H if wrong version or missing signature feature |
| 2 | Silhouette reads at 64 px and shows direction | | |
| 3 | Proportions: primary ratios within 5%, secondary within 10%, exaggerations listed | | |
| 4 | Depth: side and top views match reference or recorded decisions | | |
| 5 | Scale against R6 and existing in-game version | | |
| 6 | Smoothness: no visible facets on curves (owner rule) | | H if faceted organic or curved surface |
| 7 | Edges: bevels catch light; no razor or hairline bevels | | |
| 8 | Topology health: watertight, normals out, no slivers, budget met | | H if open single-sided surfaces or over platform cap |
| 9 | Shape language consistent with the hero; no unexplained greebles | | |
| 10 | Value: focal end clearest; pieces separated in greyscale; no pure black/white | | |
| 11 | Colour: hero palette; saturation focused; arena contrast | | |
| 12 | Detail distribution: rest areas; no noise at gameplay distance | | |
| 13 | UV/texture: no stretching, seams hidden, padding, density matched | | |
| 14 | Rules: lantern method (no shells), no modelled hair, no text in textures, effects not meshes (GL constructs excepted) | | H on any violation |
| 15 | Export contract: names, pivot, manifest, settings recorded | | |
| 16 | In-game: Studio capture matches Blender intent (scale, facing, shading) | | Unverified if no import |

**Verdict**: accept only with no hard fails, no zeros, and total of at least 24 of the 32 points scored over the criteria that were verifiable. Report: score table, the three most important fixes, unverified criteria.

**Counterexamples to calibrate reviewers** (from the vault): a front mask that matches while depth is wrong (Studio Mastery lab); the Skins327 shell skins (fails 14); faceted Kahndaq jars (fails 6); a shield facing inward after import (fails 16); a blank shield face (fails 1 and 12).

## Failure checklist
- [ ] Scored criteria without seeing the needed view.
- [ ] Praised detail while silhouette fails.
- [ ] Ignored a hard fail because the total was high.
- [ ] Author graded their own work as the only review.

## Sources
- [official] Valve, Dota 2 Character Art Guide, https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read.
- [community wiki] Polycount, Topology and Texture Coordinates. Read (notes 24, 30).
- [official] Roblox specifications (notes 01, 18). Read.
- [vault] Owner preferences (2026-10-11 smooth rule, 2026-10-25 skin method and rejections); F 30 Pre-ship visual acceptance checklist and F 29 Red-team and independent review (index-level); Studio Mastery 01 counterexample. Read.

## Evidence limits
The 24-of-32 threshold is a proposal. The rubric hasn't been calibrated on real reviews yet.

## Next exercise
Score two existing assets with it (one approved lantern skin piece, one rejected 327 shell piece) and check that the rubric separates them clearly.

Related: [Track O index](INDEX.md) · [Export checklist](72%20Export%20checklist.md) · [Claude prompt pack for Blender modelling via MCP](73%20Claude%20prompt%20pack%20for%20Blender%20modelling%20via%20MCP.md) · [Pre-ship visual acceptance checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md)
