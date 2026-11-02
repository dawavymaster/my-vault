---
title: Silence and the pre-impact gap
tags: [research, audio, silence, ultimate, dynamics]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Silence and the pre-impact gap

**Purpose:** use a short drop in sound *before* a big hit so the hit lands harder without raising its loudness.

## Mechanism
Loudness is judged relative to what came just before. A brief dip lets the ear's sensitivity recover, so the next sound feels bigger. God of War Ragnarok's UI/haptics lead designed a dragon's electric attack with a short moment of silence before the explosion, both for drama and to make the attack readable. Doom (2016) fades the music out during a glory-kill animation and snaps it back afterwards, so the finisher's gore and weapon sounds have room (reported by a student analysis; treat as a lead). Film editors call the same idea "the suck-out" or "the hole before the hit".

The gap does not need to be total silence. Useful forms:
- **Duck:** everything except the attacker's build-up drops 6-12 dB for 150-400 ms.
- **Filter sweep:** music and ambience low-passed down to ~800 Hz just before the hit, then opened.
- **Inhale:** a breath or energy draw-in that pulls the ear in, then the hit.
- **True silence:** 100-250 ms of nothing; rare, only for the biggest moment in a G.

## Application to Smash Universe
- **G ultimates:** every G finisher gets a pre-impact gap. The Battle Beast 324 brief already places silence before the largest strike (C5 R8 notes). Standardise: 200-400 ms duck of music, ambience and other players' combat, then the T3 hit.
- **M1 finisher:** a micro-gap is not possible at M1 cadence; instead, the finisher's whoosh has a slightly longer air build-up.
- **X/C/V charged attacks:** the charge loop cuts out 60-120 ms before release ([15 Charge-up loops](15%20Charge-up%20loops%20and%20releases.md)).
- In live matches, the duck must affect only the *participants'* clients and must not hide a third player's incoming threat for long (keep gaps under ~400 ms in gameplay; cutscenes may go longer).

Roblox implementation: tween an `AudioFader.Volume` (or legacy `SoundGroup.Volume`) on the music and ambience groups down and back; or schedule a filter change on an `AudioFilter` (Lowpass12dB, Frequency) inserted before the music output.

## Failure checklist
- [ ] The gap hides a third player's warning cue in a live match.
- [ ] The duck is restored to a stale captured volume (see [Ducking with explicit ownership](../../Development%20Studies/Audio/Ducking%20with%20explicit%20ownership.md)).
- [ ] Gap used on every ability (it stops meaning anything).
- [ ] Gap so long it feels like the game froze.
- [ ] The player's own volume or mute is overridden.

## Sources
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (silence before the dragon's explosion).
- [University course blog: Sound and Screen - DOOM](https://blog.richmond.edu/mus226-sp22-02/?p=34): search-result summary only (music fades during glory kills); lead.
- [Roblox audio effects guide](https://create.roblox.com/docs/audio/effects): read (Fader, Equalizer/Filter).
- Vault: Battle Beast Ultimate 324 C5 audio chapter.

## Evidence limits
Durations are proposals; the Doom detail comes from a student analysis, not developers.

## Next exercise
On one G cutscene, A/B a version with and without a 300 ms pre-impact duck, at the same peak level. Ask which hit feels bigger.

Related: [Index](INDEX.md) · [19 G ultimate audio arc](19%20G%20ultimate%20audio%20arc.md) · [30 Music ducking for big moments](30%20Music%20ducking%20for%20big%20moments.md) · [35 Sidechain ducking](35%20Sidechain%20ducking%20with%20AudioCompressor.md)
