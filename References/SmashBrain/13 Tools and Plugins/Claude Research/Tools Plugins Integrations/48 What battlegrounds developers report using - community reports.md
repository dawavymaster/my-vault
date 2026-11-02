---
title: "What battlegrounds developers report using - community reports"
tags: [tools, research, campaign-2026-10-25, community, battlegrounds, reports]
date: 2026-10-25
---

# What battlegrounds developers report using - community reports

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
**Every item in this note is a community report, not a verified studio stack.** No 2025–2026 interview or devlog was found in which Strongest Battlegrounds, Jujutsu Shenanigans or Heroes Battlegrounds developers describe their tools.

What scattered DevForum and job posts report:
- **Moon Animator 2** is the most-cited combat and cutscene animator. Sources: DevForum threads 3498990, 3533459, 3268762 and 3255836, plus job posts asking for "Moon Animator 2 / Blender".
- **Blender plus an exporter** is recommended for advanced cutscenes because of IK and curves. The camera is Motor6D'd to a part on the rig, and AnimationEvent markers trigger VFX (threads 3836175, 3686403, 4770365).
- **Built-ins:** AnimationEvent markers, and `GetServerTimeNow` for music sync (thread 3686403).
- **ShapecastHitbox and RaycastHitbox** are cited for melee hit detection (thread 3624241).
- **JJS** has an in-game Skill Builder with a "VFX block" (YouTube; inferred, not developer-stated).
- **Cost:** some developers cannot buy Moon Animator 2, for example because a local bank card was refused (thread 4770365).

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [DevForum 3836175](https://devforum.roblox.com/t/3836175) | community | 2026-10-25 |
| [DevForum 3686403](https://devforum.roblox.com/t/3686403) | community | 2026-10-25 |
| [DevForum 4770365](https://devforum.roblox.com/t/4770365) | 2026-08-01 | 2026-10-25 |
| [DevForum 3498990](https://devforum.roblox.com/t/3498990) | community | 2026-10-25 |

## Maintenance, license and cost
Not applicable: these are reports, not a tool.

## How it plugs into SMASH
1. **Pattern already in use:** "animation markers drive VFX and camera" is what SMASH is building with Eclipse markers and Forge. These reports confirm the pattern, not a tool choice. See [Eclipse and Forge synchronization](../../Plugin%20Training/Eclipse%20and%20Forge%20synchronization.md).
2. **Music sync:** `GetServerTimeNow`-based cutscene music sync fits the existing `ClockSync150` read-only time handshake.
3. **Game footage studies** in the [Plugin ecosystem studies](../../../90%20Research%20Archive/Campaigns/Plugin%20Ecosystem%20and%20Game%20Studies%202026-10-17/INDEX.md) stay the reference for *look*. Footage does not reveal tools.

## Risks
Treating hearsay as a recommendation, or copying a rival's assets.

## Verdict
**adopt-candidate** for the *patterns* (markers, server-time sync). No tool change follows from these reports.

## Destination witness (prove before adopting)
Run one cutscene in a 2-client test with music started at a `GetServerTimeNow` offset. Pass when both clients' captures show the beat aligned within 1 frame at the impact marker.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
