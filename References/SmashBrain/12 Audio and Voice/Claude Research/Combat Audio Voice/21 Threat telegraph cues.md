---
title: Threat telegraph cues
tags: [research, audio, telegraph, readability, counterplay]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Threat telegraph cues

**Purpose:** give every dangerous wind-up a sound that lets the target react, consistent across heroes, so audio supports counterplay.

## Mechanism
A telegraph is a promise: "in N milliseconds, this will hurt you". It works when it is consistent (same family for the same danger), early enough (the reaction window exists), spatial (you can tell where it comes from) and distinct from ordinary combat noise. God of War Ragnarok gave a dragon's electric attack a buildup and a brief silence before the explosion to make it readable; Odin's attack timing changes by fight phase, which the audio follows. The Overwatch team built a "threat points" system so enemies aiming at you rose in the mix. Pavlovian conditioning (an Overwatch pillar) means a cue repeated consistently becomes a reflex.

Human simple reaction to sound is commonly cited around 150-200 ms, and choice reactions take longer, so a telegraph shorter than ~250 ms is mostly cosmetic.

## Application to Smash Universe
Three global telegraph families, flavoured per hero:

| Family | Meaning | Sound grammar | Minimum lead |
|---|---|---|---|
| Rising | "big hit coming, get out" (charged X/C/V, G start) | rising pitch/filter, building layers | 300-600 ms |
| Lock-on | "you are targeted" (homing, grab reach) | short pulsing beeps or tonal ping, from the attacker | 250-400 ms |
| Ground | "area attack here" (slams, eruptions) | low rumble rising from the ground point | 400-800 ms |

Rules:
- Telegraphs come from the attacker or the danger area (3D), never 2D centre.
- The targeted player hears the telegraph about +2-3 dB louder than bystanders do (threat weighting, [33](33%20Threat-weighted%20mixing.md)).
- Telegraphs are never randomized in pitch enough to change their contour.
- If a move has no reaction window by design (fast M1s), it gets no telegraph; don't fake one.
- Pair each telegraph with a visual for deaf/hard-of-hearing players (Track D carries visuals).

## Failure checklist
- [ ] Telegraph starts too late to react (<250 ms).
- [ ] Each hero invents its own warning grammar.
- [ ] Telegraph masked by music or ambience in a busy fight.
- [ ] Telegraph plays 2D (no direction).
- [ ] Information conveyed only by sound.

## Sources
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary.
- [PCGamesN: Overwatch GDC talk](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support): read via fetch summary (threat points).
- [Xbox Accessibility Guideline 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104): read (important audio cues need visual equivalents).
- Vault: [Spatial warnings and listener perspective](../../Development%20Studies/Audio/Spatial%20warnings%20and%20listener%20perspective.md).

## Evidence limits
Reaction-time figures are general human-factors knowledge, not sourced here. Lead times are proposals to be checked against each move's frame data.

## Next exercise
For each X/C/V with startup over 15 frames, list its telegraph family and lead time in ms; flag any with startup long enough to warn but no telegraph.

Related: [Index](INDEX.md) · [15 Charge-up loops](15%20Charge-up%20loops%20and%20releases.md) · [20 Ultimate announcements](20%20Ultimate%20announcements%20for%20allies%20and%20victims.md) · [49 Captions for important sounds](49%20Captions%20for%20important%20sounds.md)
