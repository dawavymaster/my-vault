---
title: Ghost Rider combat identity packet
tags: [research, hero-identity, combat, ghost-rider, marvel, mvc]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Ghost Rider combat identity packet

**Purpose:** Ghost Rider is judgment on a chain: he stands his ground, controls space with a long burning whip and reels sinners in. He must not feel like Scorpion with a skull. Archetype: Duelist (chain reach) / Grappler.

## Identity anchor
The MvC wiki lists Johnny Blaze's powers as hellfire projected from mouth, eyes, hands and chest; a mystical penance chain that lengthens and channels hellfire; the **Penance Stare**, which makes victims feel the pain they've caused (with noted exceptions such as the soulless or symbiote-bonded); and a demonic motorcycle that rides up walls. Gameplay: a hard-hitter with frightening reach who controls space with attacks rather than mobility, pokes from distance and reels foes in, and has no full-screen moves. UMvC3 specials: **Hellfire**, **Chain of Rebuttal**, **Chain of Punishment**, **Judgment Strike**, **Chaos Bringer**, **Hell's Embrace**, **Conviction Slam**; hypers **Hellfire Maelstrom**, **Spirit of Vengeance** (bike), **Penance Stare** (level 3). Sources: [MvC wiki, Ghost Rider](https://marvelvscapcom.fandom.com/wiki/Ghost_Rider), [UMvC3 move list](https://marvelvscapcom.fandom.com/wiki/List_of_Marvel_moves_in_Ultimate_Marvel_vs._Capcom_3).

## Stance and body language
Upright, shoulders rolled back, chain looped over a fist and trailing on the ground. Slow, heavy walk; the skull tilts slowly to look at you. The chain does fast things; his body does slow things. Compare Scorpion: Scorpion is fast and bladed; Ghost Rider is planted and broad.

## Current SMASH kit (pre-scale)
X Hellfire Lash (full-length chain arc to 14 studs, 24 + burn, 11 s) · C Chain Hook (30 studs, drag, uppercut 16, blocking stops the drag, 13 s) · V Hellcycle (bike of fire and bone, ride 34 studs through enemies, 26, knockdown, fire road, 16 s) · G Penance Stare (collar grab, lift to eye line, hellfire through them 1.6 s, 46, 28 s) · RMB Hellfire Step (15-stud burning dash, flames burn).

**Rule audit:** V's knockdown conflicts; riders are bowled aside instead.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Chain/whip family: short lash, return lash, overhead lash, wide circle (hit 4 reaches 6 studs). It's the longest M1 reach in this track; balance by slower recovery inside the timing. |
| X | **Signature:** a wide horizontal arc of burning chain; the chain is heavy (curved, sagging) unlike Scorpion's straight taut rope. |
| C | Throws the chain, hooks, drags (0.35 s hold), uppercut. To separate from Scorpion: the chain *wraps* the victim (coils), and Ghost Rider stays planted while they're dragged to him. |
| V | The Hellcycle materialises under him from fire and bone (a model) and leaves a burning road. |
| G | The Penance Stare: lift, stare, hellfire through the eyes. Long stun allowed. |
| RMB | Burning dash leaving a fire patch. |

## Pose ledger ideas (R6)
1. **Planted idle:** Root 0 / Torso upright, shoulders back (lean back 5°) / Head tilt 10° slow / R arm 30° fwd, chain wrapped around the fist, slack to the floor / L arm 10° / Support both.
2. **Lash wind:** Torso yaw AT 60° / R arm 120° back-side / Hold 4f.
3. **Lash release:** Torso yaw TT 50° / R arm 90° side sweeping to front over 6f / chain follows with 3f lag (overlap) / Support L.
4. **Planted drag:** Torso lean back 20° / R arm 70° back / L arm 40° fwd / Root −0.2 / Support both / feet don't move.
5. **Penance lift (G):** R arm 140° fwd (holding the victim at eye level) / Head fwd into the victim's face / Hold.

## VFX palette
Core #FFF7D6, body #FF9A2E, edge #1A1A1A smoke; bone-white embers #F0E8D8 as his unique accent. The chain glows along its links (Beam with an ember texture). The skull flames upward constantly (attached flipbook flames).

## Counterplay
- X: T 0.25 s wind · A step inside or outside the arc · W slow return.
- C: T throw arm · A block (stops the drag) · W 0.5 s reel.
- V: T bike materialises · A sidestep the straight path and avoid the fire road.
- G: T must be within 12 studs, collar grab · A keep range.

## Cutscene beats (G)
1. Trigger: collar grab. 2. Commit: the skull pushes into the victim's face, eye sockets ignite. 3. Displacement: the victim's view: a burning desert road under a red sky. 4. Escalation: the chain wraps them, the bike roars past, hellfire rises. 5. Signature image: two burning eye sockets filling the frame. 6. Resolution: hellfire pours through them. 7. Handback: dropped, knocked down; he walks away dragging the chain.

## Failure checklist
- [ ] His chain moves like Scorpion's straight rope.
- [ ] He moves quickly between attacks.
- [ ] V knocks down.
- [ ] The skull's flames stop when he's idle.

## Sources and what was read
- [MvC wiki, Ghost Rider](https://marvelvscapcom.fandom.com/wiki/Ghost_Rider): Abilities, Gameplay (community wiki).
- [UMvC3 move list](https://marvelvscapcom.fandom.com/wiki/List_of_Marvel_moves_in_Ultimate_Marvel_vs._Capcom_3): move names.
- Vault: [hero note](../../SMASH%20Roster/Ghost%20Rider.md), [earlier dossier](../../Quality%20Expansion/Characters/Ghost%20Rider.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** record Scorpion's X and Ghost Rider's C side by side; the chain shapes (straight vs. sagging/coiling) must differ at normal speed.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Ghost%20Rider.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Ghost%20Rider.md) · [10 Scorpion](10%20Scorpion.md) · [81 Fire and chain family](81%20Family%20-%20fire%20and%20chain%20users.md)
