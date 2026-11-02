---
title: "Springs and motion - Ripple and spr for UI and camera feel"
tags: [tools, research, campaign-2026-10-25, luau, library, ui, camera]
date: 2026-10-25
---

# Springs and motion - Ripple and spr for UI and camera feel

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Ripple** (littensy, v0.10.2, 2026-07-18) offers springs, tweens and motion values.
- **spr** (Fraktality) is a single-module spring library (`spr.target`). It has no releases and its Wally id is unverified, so it is copied in by hand.
- **Flipper** is stale (last push 2021).

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [littensy/ripple](https://github.com/littensy/ripple) | littensy/ripple@0.10.2 (2026-07-18) | 2026-10-25 |
| [Fraktality/spr](https://github.com/Fraktality/spr) | no releases; push 2024-07-31 | 2026-10-25 |
| [Reselim/Flipper](https://github.com/Reselim/Flipper) | stale 2021-11-25 | 2026-10-25 |

## Maintenance, license and cost
All MIT and free.

## How it plugs into SMASH
SMASH today is a Studio-authored place of versioned scripts (for example `CombatAssist088`, `ClockSync150`; see [Code map](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Code%20map.md)), with no Wally/Rojo package tree in production. Any library enters as a **vendored ModuleScript in a disposable place first**, never as a live rewrite.

1. **Use:** critically damped springs for HUD bars, damage numbers, shop card hover and camera offset recovery after hits. These are more natural than fixed TweenService curves when targets change mid-motion.
2. **Pilot:** vendor spr, a single file, into a disposable place and apply it to one health bar.
3. **Do not use** springs on character animation. Eclipse owns motion, and approved locomotion is preserved.

## Risks
- Spring overshoot can look "floaty".
- Camera springs can cause motion sickness; test with the owner.

## Verdict
**pilot** spr on one UI element.

## Destination witness (prove before adopting)
Apply rapid damage ticks to a test health bar in a playtest, captured at normal speed. Pass when there is no jitter or overshoot past the target, and the owner prefers it over the current tween.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
