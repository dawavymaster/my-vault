---
title: "AI video mocap services - Rokoko Vision DeepMotion Move.ai Plask QuickMagic"
tags: [tools, research, campaign-2026-10-25, animation, ai, mocap]
date: 2026-10-25
---

# AI video mocap services - Rokoko Vision DeepMotion Move.ai Plask QuickMagic

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
Services that turn video into humanoid motion (FBX/BVH):

| Service | Free tier | Commercial use | Notes |
| --- | --- | --- | --- |
| Rokoko Vision | 30 s video per month | Unclear for Vision output | Paid $12–70/mo |
| DeepMotion Animate 3D | 60 s per month, **personal non-commercial** | Paid plan required | Hands and face cost extra |
| Move.ai Move One | 30 one-time credits | Standard $50/mo or higher (from search summaries) | — |
| Plask | 15 s per day | Not stated | Standard $18, Pro $50 |
| QuickMagic | Unverified (pricing page 404) | Unverified | — |
| Autodesk Flow Studio (ex-Wonder Studio) | Free tier with watermark and 300 credits | — | From press reports |

**Radical's portal closed on 2026-07-06** after Autodesk acquired its technology.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Rokoko pricing](https://www.rokoko.com/pricing) | Starter free / $12 / $28 / $70 | 2026-10-25 |
| [DeepMotion pricing](https://www.deepmotion.com/pricing-animate3d) | Freemium (non-commercial) | 2026-10-25 |
| [Plask pricing](https://plask.ai/pricing) | Free / $18 / $50 | 2026-10-25 |
| [Move.ai](https://www.move.ai/) | pricing from help-centre search summaries (unverified) | 2026-10-25 |

## Maintenance, license and cost
All are proprietary subscriptions. Free tiers are mostly non-commercial.

## How it plugs into SMASH
1. **R6 caveat:** every service outputs elbows and knees. R6 has six rigid parts, so output is **timing and weight reference only**.
2. **Flow:** record a reference clip (the owner acting a move, or licensed footage), run the free tier for a **non-shipped** reference, retarget onto an R6 proxy in Blender ([note 43](43%20Blender%20retargeting%20-%20Retarget%20extension%20Expy%20Kit%20Rokoko%20add-on%20Auto-Rig%20Pro.md)), study poses and timing, then hand-author in Eclipse.
3. **Comparison:** Roblox's own [Animation Capture](19%20Roblox%20Animation%20Capture%20from%20video%20-%20beta%20and%20R15%20only.md) does the same for free inside Studio. Try it first.

## Risks
- Uploading video of real people.
- Non-commercial free tiers.
- Accounts are required (an owner action).
- Mushy motion if used directly.

## Verdict
**skip** paid services. Use Roblox Animation Capture first; **pilot** one free-tier service only if Capture fails.

## Destination witness (prove before adopting)
Capture the same 3-second punch with Roblox Animation Capture and one free service. Pass when the better result yields contact-frame timing within ±2 frames of the reference footage.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
