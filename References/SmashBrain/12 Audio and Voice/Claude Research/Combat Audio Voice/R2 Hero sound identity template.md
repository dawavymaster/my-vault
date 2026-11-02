---
title: Hero sound identity template
tags: [research, audio, template, character-identity, deliverable]
date: 2026-10-25
status: template
implementation: false
---

# Hero sound identity template

**Purpose:** a fill-in template that defines one hero's complete sound identity before any asset is made, so every helper builds the same character.

## How to use
Copy the block below into the hero's note (e.g. `Heroes/<Hero>.md` under "## Sound identity"), fill every field, and get owner approval for the one-line identity and the signature cue before producing assets. Pull move names from the hero's kit table. Do the signature cue first (Insomniac designed Spider-Man's web shot before anything else).

```
## Sound identity (<Hero>)  - date, status
One-line identity: <e.g. "Fast, precise, tech-assisted street fighter: leather, cable, click">
Weight class: Speed / Balanced / Heavy / Energy        (note 08)
Archetype + source families (2-4): <e.g. tech/armour: servos, cable, leather, small metal>   (note 67)
Target material (when hit): Flesh / Metal / Heavy / Energy                                  (note 09)
Signature cue (designed first): <what, length, where it plays>

Movement
  Footsteps: <class base + sweetener?>  Landing: <light/medium/heavy>
  Special traversal: <flight loop / glide / web swing / none>

M1
  Whoosh family: <length, brightness>
  Impact sweetener: <what, -dB, which hits>
  Finisher addition: <layer>

Abilities (copy rows from the kit)
| Key | Move | Template (R1) | Launch | Travel/loop | Hit (tier) | Miss/cancel | Telegraph family |
| X | | | | | | | |
| C | | | | | | | |
| V | | | | | | | |
| G | | | | | T3 | | |

Voice
  Delivery adjectives: <2>
  Lines: Spawn / Hit / Kill / Ability1 / Ability2 (+G) - ids, measured LUFS, gain
  Voice source and consent status: <stock/designed/human with release/clone + source>   (note 62)
  Processing: <baked chain>                                                             (note 51)
  Efforts set: <categories and counts>                                                  (note 46)

States
  Buffs/loops: <list with stop conditions>

Ultimate arc
  Activation sting, build, gap, climax, aftermath, handback notes                       (note 19)

Mix notes
  Things that must never be louder than: <...>
  Conflicts with other heroes: <who sounds similar, and the differentiator>

Evidence
  References inspected (paths, times), listening devices, measurements, owner feedback
```

## Rules
- No field may say "epic" or "cool"; describe materials, lengths and levels.
- Every ability must name its R1 template and tier.
- Voice source and consent status is mandatory for new heroes.
- Heroes in the same archetype list a differentiator.

## Failure checklist
- [ ] Assets made before the identity is approved.
- [ ] Missing miss/cancel sounds (abilities feel broken when they whiff).
- [ ] Missing stop conditions for loops.
- [ ] No evidence section.

## Sources
Derived from this track's notes and the case studies in [68](68%20Shipped%20game%20audio%20case%20studies.md) (Insomniac signature-first, MK1 sonic profiles, Spider-Man 2 separate hero sets).

## Evidence limits
Template only.

## Next exercise
Fill it for one hero end to end (see [R3](R3%20Hero%20identity%20worked%20examples.md)) and time how long it takes; trim fields nobody uses.

Related: [Index](INDEX.md) · [R1 Recipes](R1%20Recipes%20per%20move%20tier.md) · [R3 Worked examples](R3%20Hero%20identity%20worked%20examples.md) · [Heroes index](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/INDEX.md)
