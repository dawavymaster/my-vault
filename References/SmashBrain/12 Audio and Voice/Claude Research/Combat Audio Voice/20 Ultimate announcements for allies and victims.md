---
title: Ultimate announcements for allies and victims
tags: [research, audio, ultimate, voice, readability]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Ultimate announcements for allies and victims

**Purpose:** decide how an ultimate's activation is announced so that the people it threatens can react, and the user feels powerful, without three voices shouting at once.

## Mechanism
Overwatch's pillars include descriptive hero voice-over: when a hero activates an ultimate, a voice line announces it so every player knows what is coming. From general knowledge of the game (not verified for this note), many ultimates have a louder, more distinctive version for enemies than for allies, because the enemy is the one who must react. The same principle shows up in God of War Ragnarok's threat system: attacks aimed at the player get mix focus.

Two different audiences, two different needs:
- **Victims/enemies:** a clear, spatial, unmistakable warning that starts early enough to react.
- **The user:** a power fantasy confirmation (the hero's line, a sting); they already know it's coming.
- **Bystanders:** a softer version; they need awareness, not alarm.

## Application to Smash Universe
SMASH is free-for-all style, so "allies" are rare; the split is *user* vs *everyone else in range*.

| Listener | Sound | Spatial | Level |
|---|---|---|---|
| User | hero G line (Ability1 kind, `HeroVO_<Hero>_Ability1`) + activation sting | 2D | normal VO level |
| Players targeted or within ~40 studs | 3D activation sting with a sharp, high-contrast front; G line audible as "other players' lines nearby" | 3D from the user | +2 dB over normal combat |
| Players further away | sting only, rolled off | 3D | normal falloff |

Rules:
- The owner wants other players' voice lines audible nearby without a jumble (2026-10-12). Only one ultimate line plays per listener at a time; a second simultaneous G line is dropped for that listener, the sting still plays.
- The warning precedes the cutscene by at least ~0.3-0.5 s if the design allows any reaction; if the ultimate is instant (cutscene grab), the sting doubles as a "you've been caught" cue for the victim.
- Each hero's sting must be distinct enough to identify the hero ([R2 template](R2%20Hero%20sound%20identity%20template.md)).

## Failure checklist
- [ ] Two G lines overlapping for one listener.
- [ ] Victim gets no warning distinct from normal combat.
- [ ] Sting identical for every hero.
- [ ] Bystanders across the map hear the full warning (alarm fatigue).
- [ ] Activation line plays even when the ultimate fails to start.

## Sources
- [PCGamesN: Overwatch GDC talk](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support): read via fetch summary (descriptive VO as a pillar). The article did not cover friendly/enemy line versions; that detail is unverified recall.
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (attacks aimed at the player get focus).
- Vault: [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md), owner preferences 2026-10-12.

## Evidence limits
The Overwatch friendly/enemy split is not sourced in this session. Distances are proposals.

## Next exercise
Play two G activations 0.5 s apart near a test listener and verify only one line plays and both stings are identifiable.

Related: [Index](INDEX.md) · [19 G ultimate audio arc](19%20G%20ultimate%20audio%20arc.md) · [21 Threat telegraph cues](21%20Threat%20telegraph%20cues.md) · [Voice concurrency in crowded fights](../../Development%20Studies/Audio/Voice%20concurrency%20in%20crowded%20fights.md)
