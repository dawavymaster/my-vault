---
title: Charge-up loops and releases
tags: [research, audio, charge, loops, abilities]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Charge-up loops and releases

**Purpose:** build charge-ups that tell the victim "something is coming and roughly when", survive any hold length and always end cleanly.

## Mechanism
A charge has unknown length (the player decides when to release), so it cannot be one fixed file. God of War (2018) used modular **Start / Loop / Release** samples for exactly this: the start plays once, the loop repeats as long as needed, and the release plays when the action ends, whatever its timing.

Readable charges rise. Three tools create rising tension:
- **Pitch or filter ramp:** the loop's playback speed climbs from about x0.9 to x1.2 over the expected charge time, or a low-pass filter opens.
- **Layer stacking:** more layers fade in at charge thresholds (stage 1, 2, 3), each a step the victim can count.
- **Pulse rate:** a pulsing loop that pulses faster as the charge grows.

A cap matters: when fully charged the sound must stop rising and hold a distinct "ready" state (a stable shimmer or a lock-in click), otherwise the victim cannot tell fully charged from almost charged.

Anime power-ups follow the same grammar: a rising roar, a crackling aura loop, and a release that cuts everything for a beat before the blast ([66 Anime SFX conventions](66%20Anime%20SFX%20conventions.md)).

## Application to Smash Universe
Template for any held X/C/V or G charge:

| Phase | Sound | Roblox approach |
|---|---|---|
| Start (0-150 ms) | inhale/energy draw-in | one-shot AudioPlayer |
| Loop | aura/crackle; speed ramps x0.9 to x1.2 | AudioPlayer.Looping, LoopRegion if the file has a pre-roll; tween PlaybackSpeed |
| Stage steps | short accent at each threshold | one-shots on threshold events |
| Full charge | lock-in accent; loop holds a fixed pitch | stop the ramp |
| Release | loop fades 40-60 ms, 60-120 ms dip, then the attack | Stop loop, then attack one-shot |
| Cancel | short "fizzle" down-sweep | one-shot; loop fades |

Use `AudioPlayer.LoopRegion` so a single uploaded file can contain a start section and a loopable middle. Add the loop to the hero's lifecycle stop list ([13 Choke and cut-off rules](13%20Choke%20and%20cut-off%20rules.md)).

Batman's Haymaker charge (owner reference: jump high and spin into the punch) is a good test case: rising whoosh per spin, then the dip, then a T2 hit.

## Failure checklist
- [ ] Single fixed file for a variable-length charge (cuts off or runs past release).
- [ ] No distinct full-charge state.
- [ ] Charge loop keeps playing after stun (G), death or cancel.
- [ ] Loop seam audible (click or level jump at the loop point).
- [ ] Charge louder than the attack it precedes.

## Sources
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary (modular Start/Loop/Release).
- [Roblox AudioPlayer API YAML](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/AudioPlayer.yaml): read (Looping, LoopRegion, PlaybackRegion, PlaybackSpeed).
- Track D: [D31 Recipe air force charge](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/31%20Recipe%20air%20force%20charge.md) for matching visuals.

## Evidence limits
Speed ramp range and timings are proposals. LoopRegion seam quality depends on the file and was not tested.

## Next exercise
Author one charge file with a start section and a loopable middle, set LoopRegion, and hold it for 0.3, 1.5 and 5 s in an offline place, checking the seam and the release each time.

Related: [Index](INDEX.md) · [12 Silence and the pre-impact gap](12%20Silence%20and%20the%20pre-impact%20gap.md) · [21 Threat telegraph cues](21%20Threat%20telegraph%20cues.md) · [R1 Recipes](R1%20Recipes%20per%20move%20tier.md)
