---
title: "Moon Animator 2 - comparison benchmark not a replacement for Eclipse"
tags: [tools, research, campaign-2026-10-25, plugin, animation, studio]
date: 2026-10-25
---

# Moon Animator 2 - comparison benchmark not a replacement for Eclipse

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Moon Animator 2 animates multiple rigs, cameras and objects on one shared timeline. Community reports name it most often for battlegrounds combat and cutscene work. The vault's Deep Archive already holds a locally cached Moon Animator package (436,978 bytes) recorded on 2026-10-14.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Creator Store listing (asset 4725618216, creator xsixx)](https://create.roblox.com/store/asset/4725618216) | updated 2026-10-21 | 2026-10-25 |
| [DevForum: Moon2Cutscene (community runtime)](https://devforum.roblox.com/t/3001411) | community tool | 2026-10-25 |
| [DevForum: Moon VFX Exporter](https://devforum.roblox.com/t/1787797) | community tool | 2026-10-25 |

## Maintenance, license and cost
- **Price:** paid, **$19.99** at the time seen (shown as 33% off). Closed source.
- **Maintenance:** actively updated, last on 2026-10-21. About 93% positive from 30k votes.
- **No author DevForum thread** was found.

## How it plugs into SMASH
1. **Owner decision (2026-10-17):** Eclipse Animator is the animation and camera tool. Moon is **not** a replacement.
2. **Allowed use:** as a reference benchmark. When an Eclipse limitation blocks a multi-rig paired grab or cutscene, compare how the same shot would be staged in Moon before proposing any change, and record the result in [Plugin training](../../Plugin%20Training/INDEX.md).
3. **Runtime gap:** camera and VFX tracks need community runtimes (Moon2Cutscene, Moon VFX Exporter). That is the same class of gap Eclipse has, so Moon does not remove it.

## Risks
- Paid.
- **Pirated "free Moon" copies on GitHub** are untrusted and illegal.
- A second timeline tool creates split ownership of animation sources.
- Community reports say it has no IK.

## Verdict
**skip** as a production tool (owner chose Eclipse). Keep it as a documented comparison only.

## Destination witness (prove before adopting)
Only if the owner asks: author the same 1-second paired grab in both tools in a disposable place. Pass when exported KeyframeSequences play identically at runtime, compared side by side at normal speed.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
