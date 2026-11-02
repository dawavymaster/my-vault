---
title: Bark system - triggers, cooldowns, pools
tags: [research, audio, voice, barks, systems]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Bark system: triggers, cooldowns, pools

**Purpose:** decide when a gameplay voice line plays, so lines feel responsive but never spammy or jumbled.

## Mechanism
A bark system has four parts:
1. **Trigger discipline:** fire only when the event adds new information or emotion (a perception threshold crossed, a kill, an ability start). A timing guide (unknown author; treat as lead) argues triggers, not cooldowns, should be the first filter.
2. **Cooldowns:** per line, per category and per speaker, so a speaker cannot chatter. A Godot dialogue plugin's example puts an 8-second cooldown on a guard's "spotted" line.
3. **Priority and preemption:** urgent lines may interrupt lesser ones, with limits so interruptions don't become constant.
4. **Pool size vs frequency:** Richard Dansky (Kotaku) explains that the faster a pool cycles, the sooner every line repeats and becomes memorable for the wrong reason; a line fine a few times per campaign grates a dozen times per level.

Wwise formalises selection with its dynamic dialogue system: a decision tree of conditions (with fallbacks) chooses which line plays, avoiding enormous switch hierarchies. God of War's companion barks were scripted "if this, then that" rules shaped by focus testing.

## Application to Smash Universe
Current behaviour (vault): Spawn plays every spawn (owner rule); other kinds are occasional; own lines subtitled; others' lines audible nearby without jumble; an optional second take alternates.

**Actual HeroVoice200 values (offline save 2026-10-22, see [70](70%20Current%20SMASH%20audio%20engine%20audit.md)):** Spawn always; Kill 60% / 30 s; Hit 45% / 22 s; Ability1/2 45% / 25 s; Sentry's Ability3 always / 15 s; a 9 s global gap between non-Spawn lines; others' lines one at a time, nearest first, 2.2 s gap, 3D up to 110 studs. These already implement most of this note. The table below is a comparison, not a replacement; the main additions worth proposing are strict take alternation and a start offset after the impact transient.

Comparison proposal:

| Kind | Trigger | Chance | Cooldown (speaker) | Priority |
|---|---|---|---|---|
| Spawn | new round spawn | 100% | n/a | 2 |
| Ability1/2 (X/C) | ability start, confirmed by server | 35-50% | 12 s per kind, 6 s any line | 3 |
| G line | G activation | 100% | n/a | 1 |
| Hit | knocked down (G) or single hit 18+ dmg | 50% | 15 s | 3 |
| Kill | round KO credited | 70% | 10 s | 2 |

Global rules:
- Per listener, at most one *other* player's line at a time; a new one is dropped (not queued) if another is playing, except priority 1.
- A speaker's higher-priority line interrupts its own lower one with a 120 ms fade.
- Never play Hit and Kill from the same speaker within 2 s.
- Lines start after the triggering impact's transient (offset 80-150 ms), not on top of it.
- Log suppression reasons (cooldown, busy, chance) during playtests to tune numbers.

## Failure checklist
- [ ] Every ability use plays its line (spam).
- [ ] Two other players' lines overlap (owner: no jumble).
- [ ] Queued lines play late, after the moment passed.
- [ ] A line triggered by a predicted, then rejected, event.
- [ ] Spawn line suppressed by a cooldown (it must always play).

## Sources
- [Kotaku: why game characters say ridiculous things](https://kotaku.com/why-video-game-characters-say-such-ridiculous-things-5921878): read via fetch summary.
- [pulsegeek: Dialogue barks timing and cooldown best practices](https://pulsegeek.com/articles/dialogue-barks-timing-and-cooldown-best-practices/): search-result summary only; lead.
- [StraySpark Godot dialog barks docs](https://www.strayspark.studio/docs/godot-dialog-system/barks): search-result summary only (8 s cooldown example); lead.
- [Wwise Help: Managing dynamic dialogue](https://www.audiokinetic.com/en/library/2025.1.12_9287/?source=Help&id=managing_dynamic_dialogue): read.
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary.

## Evidence limits
The comparison values are proposals; actual values were read from a 2026-10-22 save, not the live game.

## Next exercise
Simulate 10 minutes of a 12-player match from an event log using the actual values and count lines per minute heard by one listener; compare with how chatty playtests feel.

Related: [Index](INDEX.md) · [44 Voice line direction](44%20Voice%20line%20direction%20for%20heroes.md) · [47 Gameplay voice trigger review](47%20Gameplay%20voice%20trigger%20review.md) · [Voice concurrency in crowded fights](../../Development%20Studies/Audio/Voice%20concurrency%20in%20crowded%20fights.md)
