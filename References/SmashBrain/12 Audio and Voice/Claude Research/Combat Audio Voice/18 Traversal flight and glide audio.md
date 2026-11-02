---
title: Traversal, flight and glide audio
tags: [research, audio, movement, flight, glide, footsteps]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Traversal, flight and glide audio

**Purpose:** make movement sounds identify heroes and report speed, without filling the mix during combat.

## Mechanism
Overwatch gave every hero a unique footstep and made friendly and enemy footsteps sound different, because movement sound is identification and position information. Marvel's Spider-Man varied its city by altitude: loud and busy at street level, calmer high up, which made swinging feel emotional. Spider-Man 2's web wings were built "audio-first": foley artists rubbed gloves and balls against fabric to make wind, and haptics followed the audio pattern.

Movement audio is the highest-frequency audio in a game (footsteps several times per second per player), so it needs the strictest limits on loudness, variants and distance.

## Application to Smash Universe
- **Footsteps:** per weight class with per-hero sweetener only for very distinctive bodies (Iron Man clank, Hulk stomp, Battle Beast dragon-step already exists in the 281 cue bank). 6-8 variants, speed +/-6%. Other players' footsteps audible to about 40-60 studs; own footsteps quieter than others' (you know where you are).
- **Landing:** a landing tier based on fall height (small, medium, heavy). Heavy heroes add ground debris. Never sound like a knockdown.
- **Flight loop:** a wind loop whose volume and brightness follow speed (tween PlaybackSpeed x0.9-1.15 and volume with velocity). Flying heroes (BZ1 Movement Pack rules exclude flyers) stay unchanged in movement; only audio is added.
- **Glide (Batman):** owner rule 2026-10-24/25: hold Space to glide, cape morphs into wings. Audio: cape flap on the morph, a fabric-tension wind loop while held, and a short release flutter when Space is let go. No loop after landing.
- **Dash:** see [14 Whoosh design](14%20Whoosh%20design%20for%20swings%20and%20dashes.md).
- **Combat ducking:** during a nearby fight, other players' footsteps can drop 3-4 dB; enemy footsteps from behind should not.

## Failure checklist
- [ ] Glide or flight loop continues after landing or death.
- [ ] Own footsteps louder than enemies'.
- [ ] One footstep file for all heroes.
- [ ] Landing thud indistinguishable from a G knockdown.
- [ ] Flight loop at constant volume regardless of speed.

## Sources
- [PCGamesN: Overwatch GDC talk](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support): read via fetch summary (unique per-hero footsteps).
- [A Sound Effect: Marvel's Spider-Man](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summary (altitude-based intensity).
- [MobileSyrup: Spider-Man 2](https://mobilesyrup.com/2023/10/19/insomniac-games-marvels-spiderman-2-ps5-tech-interview): read via fetch summary (web wings audio-first, fabric wind foley).
- Vault: owner preferences on Batman's glide; CLAUDE.md (BZ1 Movement Pack 322, flyers unchanged).

## Evidence limits
Distances and dB offsets are proposals. SoundService.CharacterSoundsUseNewApi exists, which means default character sounds can move to the new API; how SMASH's custom footsteps interact with defaults was not checked.

## Next exercise
List which heroes currently have custom footsteps and which use Roblox defaults; check whether default character sounds are disabled where custom ones play (duplicate footsteps).

Related: [Index](INDEX.md) · [41 Distance rolloff curves](41%20Distance%20rolloff%20curves%20for%20arenas.md) · [42 Self versus others](42%20Self%20versus%20others%20perspective.md) · [08 Speed versus heavy](08%20Speed%20heroes%20versus%20heavy%20heroes.md)
