---
title: "Roblox Animation Capture from video - beta and R15 only"
tags: [tools, research, campaign-2026-10-25, roblox, animation, mocap, ai]
date: 2026-10-25
---

# Roblox Animation Capture from video - beta and R15 only

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Animation Capture is a **beta** feature, turned on in File > Beta Features > Live Animation Creator. It converts a short video into editable Animation Editor keyframes. Input requirements:
- an mp4 or mov **under 15 seconds**;
- one person, well lit;
- a single continuous shot from a stable camera.

It takes about a minute. Face capture by webcam also exists, for clips up to 60 seconds.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Animation capture docs](https://create.roblox.com/docs/en-us/animation/capture) | beta | 2026-10-25 |

## Maintenance, license and cost
- Free, built in, maintained by Roblox, but in beta.
- **The docs mention only R15. R6 support is not documented.**

## How it plugs into SMASH
1. SMASH heroes are R6 rigid-limb, so this cannot produce final animation.
2. **Possible use:** capture the owner or a reference actor performing a move onto an R15 dummy in a disposable place, to get **timing and root-motion reference**. Read off key poses, then re-author them in Eclipse within R6 limits, following the [R6 directive](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md).
3. **Never** retarget R15 capture output straight onto R6 heroes. Elbows and knees are lost, and the result twitches.

## Risks
- Privacy: video of real people goes to Roblox.
- Beta changes.
- Mistaking capture output for finished animation.

## Verdict
**pilot** as a timing-reference tool only.

## Destination witness (prove before adopting)
Capture a 3-second punch onto an R15 dummy. Pass when the contact-frame timing read from it matches the reference footage within ±2 frames. The R6 version is then hand-authored.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
