---
title: "Suppress with tiny weight instead of Stop"
tags: [research, animation, roblox, blending, track-h, claude-campaign]
date: 2026-10-25
---

# Suppress with tiny weight instead of Stop

**Purpose:** document a Roblox-staff-recommended trick that prevents the one-frame "default pose flash" between animations, and say when SMASH should use it.

## Mechanism (own words)

The 2021 runtime announcement warns: stopping a track with `Stop()`, or setting its weight to 0, can briefly show the character's default stance. This is most likely when the next clip is playing for the first time (still loading) or when fade times are 0. The staff fix is to **keep the old track playing at a tiny weight such as 0.0001** with `AdjustWeight`, instead of stopping it. The cost is that the suppressed track is still evaluated every frame; for momentary suppression that cost is about the same as a stop/restart with non-zero fades.

The community blending shim (2043839) uses the same idea with 0.001.

Related community symptom: "animation lag on start" (1863307). The first play of a tool-equip clip hitched; the advice was to load the track at script start rather than inside the Equipped handler, because the first load fetches data.

## When to use it in SMASH

| Case | Use tiny-weight suppress? | Why |
|---|---|---|
| Idle under a looping combat stance that comes and goes every few seconds | Yes | Avoids flashing to T-pose/rest between stance toggles |
| Locomotion during a short grab hold (≤0.35 s) | Yes | Locomotion resumes instantly with no reload pop |
| Long cutscene (40 s) | No; stop with a 0.2 s fade | Paying evaluation cost for 40 s is waste |
| Victim reaction replacing another reaction | No; reaction is higher priority anyway | Priority already hides the lower track |

Reasonable values: 0.0001-0.001. Restore with `AdjustWeight(1, 0.1)`.

## Failure checklist

- [ ] One-frame rest-pose flash between two clips (the symptom this fixes).
- [ ] Suppressed tracks never restored or never stopped (leak of evaluation cost).
- [ ] Tiny-weight trick used instead of proper priorities.
- [ ] Tracks loaded inside the event handler that plays them for the first time.

## Sources and what was read

- Roblox staff announcement: https://devforum.roblox.com/t/1320674. Read ("Option 2 - Managing Blend Weight Sum").
- DevForum (lead): "Replication of old animation blending", https://devforum.roblox.com/t/2043839. Read.
- DevForum (lead): "How to stop this animation lag on start?", https://devforum.roblox.com/t/1863307. Read.

## Evidence limits

The flash and its fix are described by Roblox staff, but were not reproduced here.

## Next exercise

Toggle a stance overlay on and off 10 times with Stop/Play versus AdjustWeight(0.0001)/AdjustWeight(1); record a 60 fps capture and count rest-pose frames.

Related: [Track H index](INDEX.md) · [Play/Stop behaviour](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md) · [Loading tracks once](19%20Loading%20tracks%20once%20and%20the%20Animator%20contract.md) · [Same-priority blending](13%20Same-priority%20blending%20after%20the%202022%20weighted-blend%20fix.md)
