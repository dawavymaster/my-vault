---
title: Voice limits, priority and stealing
tags: [research, audio, mix, performance, priority]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Voice limits, priority and stealing

**Purpose:** cap how many sounds of each kind can play at once and decide which one yields, so 12-player fights stay readable and cheap.

## Mechanism
Wwise manages concurrency with three properties: a **playback limit** (maximum simultaneous instances of an object or group), a **playback priority** (which instance is stopped when the limit is exceeded) and a **volume threshold** (sounds quieter than this are not played at all). When priorities tie, the designer chooses to kill the newest or the oldest instance. Middleware also uses "virtual voices": a sound over the limit keeps its timeline silently and can resume if it becomes important again.

The design value: in a big fight, the 15th simultaneous punch adds nothing but mud and CPU. Limiting per category keeps each category legible.

## Application to Smash Universe
Roblox has no built-in playback limits, so SMASH needs a small client-side voice manager. Proposed caps per listener:

| Category | Max concurrent | When full, steal | Priority (1 high) |
|---|---|---|---|
| Threat (telegraphs, ult stings) | 3 | furthest | 1 |
| Self combat | 6 | oldest | 2 |
| Voice lines | 1 self + 1 others | lower-priority line | 2 |
| Others' impacts | 8 | quietest (furthest) | 3 |
| Others' whooshes | 4 | quietest | 4 |
| Efforts/pain vocals | 3 | oldest | 4 |
| Footsteps (others) | 6 | furthest | 5 |
| Debris/tails | 4 | oldest | 6 |

Plus a **distance/volume threshold**: if `AudioEmitter:GetAudibilityFor(listener)` (returns 0-1, including distance and angle) is below ~0.05, don't start the sound at all. That API exists on the new emitter and is a cheap gate.

Pooling: keep a pool of pre-wired AudioPlayer+Emitter rigs per category and reuse them (stop, re-assign asset, play) instead of creating and destroying instances per hit.

## Failure checklist
- [ ] No cap: 30 impacts in a pile-up.
- [ ] Caps stealing threat cues to play debris.
- [ ] New instances created and destroyed per hit (garbage and load hitches).
- [ ] Inaudible far sounds still started.
- [ ] Voice cap shared between self and others so the player's own lines get stolen by strangers.

## Sources
- [Wwise Help: Managing priority](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=managing_priority): read (playback limit, priority, volume threshold; kill newest/oldest).
- [Roblox AudioEmitter API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioEmitter.yaml): read (GetAudibilityFor, GetInteractingListeners).
- Vault: [Voice concurrency in crowded fights](../../Development%20Studies/Audio/Voice%20concurrency%20in%20crowded%20fights.md), [D24 Pooling cleanup and lifecycle](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/24%20Pooling%20cleanup%20and%20lifecycle.md).

## Evidence limits
Caps are proposals. Virtual voices are a middleware concept; SMASH would only approximate them. The cost per AudioPlayer on mobile is unmeasured.

## Next exercise
In an offline 12-bot fight, count concurrent playing sound instances per category each second (log from the voice manager) and compare with the caps.

Related: [Index](INDEX.md) · [31 Mix bus hierarchy](31%20Mix%20bus%20hierarchy%20for%20SMASH.md) · [33 Threat-weighted mixing](33%20Threat-weighted%20mixing.md) · [13 Choke and cut-off rules](13%20Choke%20and%20cut-off%20rules.md)
