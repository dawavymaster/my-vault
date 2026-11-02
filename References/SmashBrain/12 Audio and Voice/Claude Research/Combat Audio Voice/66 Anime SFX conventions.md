---
title: Anime SFX conventions
tags: [research, audio, anime, conventions, design]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Anime SFX conventions

**Purpose:** describe the recognisable sound grammar of anime fights (power-ups, teleports, clashes, sword draws) so SMASH's anime heroes (Naruto, Goku-style, Ichigo, Sukuna, Gojo) feel right without copying any show's recordings.

## Mechanism
This session found no primary interviews with anime sound staff (searches returned fan sites; noted as a gap). The conventions below are described from widely shared genre knowledge and should be treated as design vocabulary, not sourced fact:
- **Power-up / aura:** a sustained, rising roar (noise plus tonal synth), often with a crackling electric layer and a low rumble; shouting voice on top. The pitch climbs as power climbs; release cuts to a short silence, then a blast. One fan article claims the Dragon Ball power-up was built from layered synth tones, reverb and pitch shifting, hedged as likely (lead only).
- **Teleport / instant movement:** a very short, high "zip" or air-cut with almost no body, sometimes a tiny reverse-swell before it. The arrival is a soft thump or air pop.
- **Rapid exchange (barrage clash):** dense, repeating hits mixed lower than single hits, with whoosh streaks; a single heavy hit ends the barrage and stops the pattern.
- **Sword draw / slash:** a metallic "shing" ring on draw, a thin high whoosh on the cut, a delayed impact or spray after a beat (the "delayed cut" trope).
- **Beam struggle:** two sustained beams with a pulsing interference and a rising pitch as one side wins.
- **Impact frame / screen flash:** a sub-weighted boom with a bright crack, often with a brief gap before it (matches Track D's impact frames).
- **Voice as the signature:** the shouted technique name is often the most iconic "sound" (Kamehameha, Rasengan); the attack sound sits under the shout.

## Application to Smash Universe
- Anime heroes use the shared tiers but with anime grammar on X/C/V/G: rising aura charge ([15](15%20Charge-up%20loops%20and%20releases.md)), zip teleports ([14](14%20Whoosh%20design%20for%20swings%20and%20dashes.md)), shing sword draws.
- Voice technique names are part of the move; they must start before the effect peak so the shout and the hit don't collide (current Naruto lines: "Rasengan! Here I come!" fits this).
- Original designs only: build "aura roar" from licensed noise, synth and fire layers rather than recreating a specific show's effect ([61](61%20Signature%20sounds%20legal%20caution.md)).
- The owner's rule against comic onomatopoeia overlays in cutscenes means the anime energy must come from sound and VFX, not text.

## Failure checklist
- [ ] Technique shout masked by the attack sound.
- [ ] Power-up that never peaks (no distinct full-charge state).
- [ ] Teleport with a heavy body (reads as a hit).
- [ ] A recognisable copy of a specific show's effect.
- [ ] Barrage hits mixed as loud as single hits (wall of noise).

## Sources
- [Soundcy: how the Dragon Ball power-up sound was made](https://soundcy.com/article/how-did-they-make-the-power-up-sound-dragonball): search-result summary only; unverified lead.
- Genre conventions from general knowledge; no primary source read.
- Track D: [D09 Anime impact frames and screen punctuation](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/09%20Anime%20impact%20frames%20and%20screen%20punctuation.md).

## Evidence limits
Weakest-sourced note in this track: conventions are descriptive knowledge, not verified against interviews or watched footage.

## Next exercise
Watch (with owner-provided or vault-stored clips) one anime fight excerpt per hero and write a timestamped audio breakdown: aura, shout, teleports, impacts, silences. Record exact paths and times per the vault's reference-first rule.

Related: [Index](INDEX.md) · [67 Superhero power archetypes](67%20Superhero%20power%20sound%20archetypes.md) · [15 Charge-up loops](15%20Charge-up%20loops%20and%20releases.md) · [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
