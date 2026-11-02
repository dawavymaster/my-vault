---
title: Voice line direction for heroes
tags: [research, audio, voice, direction, writing]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Voice line direction for heroes

**Purpose:** write and direct (or generate) gameplay voice lines that sound like the character, fit combat timing and survive hundreds of plays.

## Mechanism
Gameplay lines are not film dialogue. Clint Hocking (quoted by Kotaku) frames barks as feedback that signals a state change, judged by usefulness, not by cinematic standards. Writers interviewed in the same piece advise: one piece of information per line, avoid puns and cartoonish one-liners (they grate in a large pool), keep lines clear and unobtrusive, and test them in runtime context because a line that reads well can sound absurd when triggered. Overwatch made hero VO a pillar because a line can announce intent faster than any visual.

Direction has three layers:
1. **Intent** (what the line does in the game): announce, taunt, react, celebrate.
2. **Attitude** (who says it): one or two adjectives per hero ("restrained, low, deliberate" for Kratos in the vault draft).
3. **Physical state** (effort level): calm at spawn, strained when hit, explosive on an ability. A line recorded calm and played during an ability sounds wrong.

## Application to Smash Universe
SMASH already has five kinds per hero (Spawn, Hit/Knocked down, Kill, Ability1, Ability2) and a written draft for 25 more, with delivery notes per hero. Direction rules to add:

| Kind | Length | Physical state | Note |
|---|---|---|---|
| Spawn (plays every spawn, owner rule) | 1.5-3.5 s | calm, confident | heard most; must age well; avoid jokes |
| Ability (X/C) | 0.6-1.8 s | explosive, on the move | must finish before the move's effect peaks or be ducked under it |
| Hit / knocked down | 0.8-2 s | strained, breathy | starts after the impact, never over it |
| Kill | 1-3 s | satisfied, controlled | others nearby hear it; not mocking minors or harm wording |
| G (where exists) | 0.8-2.5 s | maximal | the hero's signature line |

Measured issues to fix first: source loudness varies by about 21 LU ([37](37%20Measured%20loudness%20of%20SMASH%20voice%20files.md)); spawn lines longer than ~4 s risk overlapping the countdown or first fight.

Writing checks: name the move only if the move name is the hero's real catchphrase; prefer intent over description ("You're not beyond my reach" beats "I throw my axe").

## Failure checklist
- [ ] A pun or joke on the Spawn line (heard every spawn).
- [ ] Calm read on an ability line.
- [ ] Ability line longer than the ability.
- [ ] Two facts in one line.
- [ ] Line quotes copyrighted film dialogue verbatim (see [61](61%20Signature%20sounds%20legal%20caution.md)).
- [ ] Moderation-risk wording ([50](50%20Moderation-safe%20line%20writing.md)).

## Sources
- [Kotaku: why game characters say ridiculous things](https://kotaku.com/why-video-game-characters-say-such-ridiculous-things-5921878): read via fetch summary (Hocking, Dansky, writing tips).
- [PCGamesN: Overwatch GDC talk](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support): read via fetch summary (descriptive VO pillar).
- Vault: [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md), [Voice lines remaining 25 draft](../../SMASH%20Production/Voice%20lines%20remaining%2025%20draft.md), owner preferences 2026-10-12.

## Evidence limits
Line lengths are proposals; the existing lines' fit to ability timing was not measured.

## Next exercise
For each hero, compare the Ability line's duration (from the measurement table) with the ability's active duration; list lines that outlast their move.

Related: [Index](INDEX.md) · [45 Bark system](45%20Bark%20system%20triggers%20cooldowns%20pools.md) · [47 Gameplay voice trigger review](47%20Gameplay%20voice%20trigger%20review.md) · [62 AI voice cloning risk](62%20AI%20voice%20cloning%20risk%20review.md)
