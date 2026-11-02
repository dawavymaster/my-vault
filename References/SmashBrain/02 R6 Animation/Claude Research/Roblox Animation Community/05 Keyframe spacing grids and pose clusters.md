---
title: "Keyframe spacing grids and pose clusters"
tags: [research, animation, roblox, spacing, timing, track-h, claude-campaign]
date: 2026-10-25
---

# Keyframe spacing grids and pose clusters

**Purpose:** turn the Roblox community's rules of thumb about "animating on 3s/5s" and "rows of keys" into exact, checkable spacing for 30 and 60 fps clips.

## Mechanism (own words)

Moon Animator users talk about key **grids**: placing main poses every 3, 5 or 6 frames. Viewer comments on two widely viewed smoothing tutorials (seen as search snippets) say:
- 5-frame spacing is a common default, but 3-frame spacing is needed for fast movement;
- 6 frames is an alternative to 5, and 5 works better than 6 when easing is not used;
- an experienced commenter thinks in slow-in/slow-out "clusters": 2-4 rows of keys bunched around each important pose, with wider gaps between clusters.

Jespone's guide (DevForum 225752, 97k views) states the core rule in Roblox terms: in 3D, timing is how far apart keys are. Fewer frames between poses means more speed.

A 2024 Eclipse/Moon walk tutorial and a 2022 combo tutorial (chapter "Spread out the frames", YouTube dyNbP_kV4qs) teach the same thing: spread anticipation, compress the strike.

## Conversion table (exact)

| Grid | At 30 fps | At 60 fps | Use |
|---|---|---|---|
| 2 frames | 0.067 s | 0.033 s | Contact holds, impact accents |
| 3 frames | 0.100 s | 0.050 s | Strike travel, snaps |
| 5 frames | 0.167 s | 0.083 s | General breakdowns |
| 6 frames | 0.200 s | 0.100 s | Calm moves, idle breakdowns |
| 10 frames | 0.333 s | 0.167 s | Walk phases (the community's "10 phases, 0.1 s apart" guide uses 30 fps) |

Always state the authoring FPS. "Animate on 3s" at 30 fps is twice as long as at 60 fps.

## Cluster rule applied to a strike

For a 60 fps M1 jab: anticipation cluster (keys at f0, f3, f6 bunched near the load pose), a 3-4 frame strike gap with no keys, a contact cluster (f10 contact, f12 hold copy, f14 overshoot), then a wide recovery gap (f14 → f30). The gaps carry speed; the clusters carry readability.

## Application to Smash Universe

- Owner kick standard: anticipation 0.15-0.3 s, strike 3-6 frames, 2 contact frames, recovery 0.2-0.4 s. At 60 fps that is anticipation 9-18 f, strike 3-6 f, hold 2 f, recovery 12-24 f. The cluster rule fits it directly.
- Eclipse's scale-keyframes tool (J) can stretch a cluster without moving its neighbours. Use it to tune timing contrast rather than re-keying.

## Failure checklist

- [ ] Keys placed on an even grid across the whole clip (even timing, no contrast).
- [ ] FPS not stated alongside frame counts.
- [ ] A key placed inside the strike gap that slows the hit.
- [ ] Recovery as short as the strike (no settle).

## Sources and what was read

- DevForum guide (lead): "Jespone's guide to animations", https://devforum.roblox.com/t/225752. Full first post read.
- DevForum guide (lead): "Game Design - Animations", https://devforum.roblox.com/t/887018. Read (walk "10 phases, 0.1 s apart").
- YouTube description and chapters: "How to animate combos in Roblox studio, MOON ANIMATOR (2022)", https://www.youtube.com/watch?v=dyNbP_kV4qs. Description and chapter list read; video not watched.
- Search snippets (viewer comments) on https://www.youtube.com/watch?v=0vjAiAR-YFk and related smoothing tutorials. Snippets only.

## Evidence limits

The 3s/5s advice comes from viewer comments seen only as search snippets. No video was watched.

## Next exercise

Re-time one existing SMASH strike onto the cluster pattern and compare the original and re-timed versions at normal speed.

Related: [Track H index](INDEX.md) · [Linear keys as hand-made easing](06%20Linear%20keys%20as%20hand-made%20easing.md) · [A02 frame budgets](../R6%20Combat%20Animation/02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md) · [Too fast or too slow](C2%20Critique%20pattern%20-%20too%20fast%20or%20too%20slow.md)
