---
title: "Damage counters and confirmation feedback"
tags: [research, battlegrounds, genre, feedback, ui, damage-numbers, deep-dive]
date: 2026-10-25
---
# Damage counters and confirmation feedback

**Purpose.** Describe how the genre tells players "that hit counted and here's how much", and what SMASH's feedback should confirm. Read this before changing hit numbers, combo counters or hit reactions.

## Mechanism, in my words
- **Combo damage counter (JJS):** an optional red counter on the right side of the screen totals damage dealt during one combo while the target is stunned, lingers a few seconds, then resets. Above it, the damage of the last single hit is shown. It even fires on zero-damage hitboxes from Skill Builder moves, which shows it is tied to hit events, not health change.
- **Move text (HBG pass):** a paid custom message above your head when a move hits.
- **Status tells:** JJS's dummy shows a green square that turns red when stunned or ragdolled; burst targets get a white outline and orb; HBG gives a white highlight on get-up invulnerability.
- **Community feedback norm (lead):** on DevForum, a reviewer told a combat-system author to add "more response to damage other than a healthbar change, like a stun or stagger"; the author agreed it made combat more responsive.
- **Glossary:** the "hit confirm" idea: players need to know a hit landed in time to choose the follow-up.

## Application to Smash Universe
SMASH shows damage numbers and hit reactions (the tutorial mentions "damage numbers and hit reactions are the game's normal ones"). Vault research separates a correct hit from an understandable one ([Studio Mastery 01](../../Studio%20Mastery/Player%20Experience%20and%20Production/01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md)).
- **Proposals:** (1) an optional combo total like JJS's (counts damage while the target is in hitstun, fades 1.5 s after); (2) distinct feedback per outcome: hit, blocked, parried, armored, whiffed, each with its own sound and small non-mesh effect; (3) a target state tell for players who are in hitstun (subtle) so allies and enemies can read it.
- Feedback must come from server-confirmed events, with client prediction only for the attacker's own swing (see Track K; Studio Mastery note 41 on duplicate feedback).

## Failure checklist
- [ ] A hit shows damage numbers but the target doesn't react (or the reverse).
- [ ] Blocked and parried hits look the same as clean hits.
- [ ] Predicted feedback plays and then the server rejects the hit with no correction.
- [ ] Combo counters clutter the screen in 6-player fights.

## Sources
- JJS Settings (Damage Counter): https://jujutsu-shenanigans.fandom.com/wiki/Settings ; Dummy (stun indicator): https://jujutsu-shenanigans.fandom.com/wiki/Dummy
- HBG Gamepasses (Custom Move Text): https://heroes-battlegrounds.fandom.com/wiki/Gamepasses
- DevForum lead ("more response to damage"): https://devforum.roblox.com/t/3555984
- Glossary: Hit Confirm, Counter Hit, Hitstop: https://glossary.infil.net/
- SMASH: [Tutorial](../../SMASH%20Systems/Tutorial.md), [Studio Mastery 41 predicted feedback](../../Studio%20Mastery/Player%20Experience%20and%20Production/41%20Keep%20predicted%20feedback%20from%20becoming%20duplicate%20feedback.md)

## Evidence limits
Feature descriptions only; no feedback timing was measured.

## Next exercise
Record a 30-second SMASH clip of one hero hitting, being blocked, being parried and whiffing; check that each outcome is distinguishable with the sound muted and again with the picture hidden.

Related: [Track G index](INDEX.md) · [42 VFX readability](42%20VFX%20and%20camera%20readability%20conventions.md) · [43 Audio identity](43%20Audio%20identity%20-%20taunts%20kill%20sounds%20awakening%20music.md) · [39 Settings](39%20Expected%20settings%20and%20accessibility%20toggles.md)
