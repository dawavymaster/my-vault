---
title: Speed heroes versus heavy heroes
tags: [research, audio, character-identity, weight, speed]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Speed heroes versus heavy heroes

**Purpose:** decide how a hero's body type changes its combat sound without breaking the shared tier system.

## Mechanism
Insomniac's Spider-Man team first gave Spider-Man big, heavy, larger-than-life punches. It made him sound slow. They lightened the impacts, added wind and quick cloth swishes to sell velocity, and kept heavy impacts for finishers only. The lesson: *weight is a character trait*, and a fast character with heavy sounds feels sluggish even if the animation is quick.

God of War (2018) did the opposite for large creatures: more emitters (head, feet, hands, torso), more channels and more low end made Trolls feel huge, while small enemies used one mono emitter with a short audible radius.

So a hero's audio weight class should change **which layers dominate**, not the tier level:
- **Speed class** (Spider-Man, Flash, Naruto): bright transients, air and cloth, very short bodies, almost no debris; finishers get a crisp crack rather than a boom.
- **Balanced class** (Batman, Captain America, Wolverine): leather and knuckle, medium body, short tails.
- **Heavy class** (Hulk, Battle Beast, Bane, Kratos): low thick bodies, stone/ground layers, longer tails, but **the same tier timing** so the M1 cadence still sounds fast.
- **Energy class** (Green Lantern, Superman, Sentry, Cyborg): physical transient plus tonal energy tail (hum, crackle, shimmer).

## Application to Smash Universe
Pair this with Track A's weight multipliers ([A33 Character weight classes](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/33%20Character%20weight%20classes%20as%20timing%20multipliers.md)). The audio rule: a heavy hero's M1 is still T0 in loudness and tail length. It is darker, not bigger. That is exactly what went wrong with the Battle Beast M1 layers the owner removed: heavy-class *finisher* material (sledgehammer + ground impact) was used on every light hit.

Heavy heroes get their weight from:
- footsteps and landings (heavier, with ground layer),
- the finisher and X/C/V hits,
- their idle/aura (low breathing, armour creak),
- not from the M1 body.

## Failure checklist
- [ ] Speed hero with booming M1s (sounds slow).
- [ ] Heavy hero M1 with long tails (stacks into mud at M1 cadence).
- [ ] Heavy class used as an excuse for louder.
- [ ] All heroes sharing one punch file family regardless of class.
- [ ] Energy heroes with no physical transient (hits feel floaty).

## Sources
- [A Sound Effect: Marvel's Spider-Man sound](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summary (heavy punches made him feel slow; wind and cloth for speed).
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary (emitter and channel count scale with creature size).
- Owner preferences 2026-10-25 (Battle Beast hit sound removal).

## Evidence limits
Class membership for each SMASH hero is a proposal; check each hero's identity note before applying.

## Next exercise
Assign every roster hero to one of the four classes in the [R2 Hero sound identity template](R2%20Hero%20sound%20identity%20template.md) and flag any whose current M1 sound contradicts the class.

Related: [Index](INDEX.md) · [10 Shared core plus hero sweeteners](10%20Shared%20core%20plus%20hero%20sweeteners.md) · [67 Superhero power archetypes](67%20Superhero%20power%20sound%20archetypes.md) · [R3 Worked examples](R3%20Hero%20identity%20worked%20examples.md)
