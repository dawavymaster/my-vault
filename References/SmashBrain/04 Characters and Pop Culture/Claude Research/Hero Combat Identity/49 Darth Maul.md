---
title: Darth Maul combat identity packet
tags: [research, hero-identity, combat, darth-maul, star-wars]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Darth Maul combat identity packet

**Purpose:** Maul is acrobatic fury with a double-bladed saber: constant spinning pressure fuelled by hate. He must feel nothing like Vader (slow, heavy, inevitable) and nothing like Luke (defensive, measured). Archetype: Duelist / Rushdown.

## Identity anchor
Wookieepedia describes Maul as trained to be a relentless acrobatic warrior who crafted his own double-bladed lightsaber; later, after it was cut in half, he fought with a single blade using Makashi flourishes. His style is linked to **Juyo (Form VII)**, which Wookieepedia describes as the most aggressive form, one that requires drawing on anger and negative emotion to fuel a relentless assault. Sources: [Wookieepedia, Darth Maul](https://starwars.fandom.com/wiki/Darth_Maul), [Wookieepedia, Form VII](https://starwars.fandom.com/wiki/Form_VII).

## Stance and body language
Low, coiled, saber held horizontally across the body or behind the back, head lowered with eyes up (a predator stare). Constant motion: spins, flips, twirls between strikes. Every strike flows into the next blade end. Snarls.

## Current SMASH kit (pre-scale)
X Saber Spin (buzzsaw spin, stalk 10 studs, five hits, 11 s) · C Force Choke (seize within 18 studs, lift, choke, fling, 14 s) · V Saber Throw (spinning arc, cuts going and coming, 16 s) · G Duel of the Fates (four-cut flurry, Force push into a wall, leaping overhead, 28 s) · RMB Sith Flip (16-stud front flip).

**Rule audit:** C's choke-lift must be ≤0.35 s, then fling. Note that Vader also has a Force choke ([Vader note](../../SMASH%20Roster/Darth%20Vader.md)); Maul's should be quicker and more violent (a yank and throw) to differ from Vader's slow, held choke.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Double-blade family: front-end cut, back-end cut (torso spin carries the other blade), double spin, overhead with both ends. The 360° spin is the identity. |
| X | **Signature:** the saber spins in front of him like a buzzsaw (prop rotation) while he stalks forward. |
| C | A one-hand Force grip, a sharp yank up, then a hurl. Short and angry, not a held, solemn choke (Vader's). |
| V | Throws the spinning saber in a wide arc; he's unarmed (and exposed) until it returns. |
| G | The relentless duel: flurry, Force push, leaping overhead. |
| RMB | Acrobatic front flip, saber held clear. |

## Pose ledger ideas (R6)
1. **Predator stance:** Root −0.35 / Torso lean fwd 15°, yaw AT 30° / Head down 10°, eyes up / R arm 70° fwd holding the saber horizontal / L arm 40° fwd / wide stance / Support both.
2. **Buzzsaw:** R arm 90° fwd, saber spinning / Torso upright / Root travel +10 studs over the move.
3. **Back-end cut:** Torso yaw 180° turn (keyed every 60°, see [spins](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)) / R arm 90° side / Support pivots on L.
4. **Force yank:** L arm 100° fwd, hand clawed, then 150° up / Torso lean back 10° / Hold ≤0.35 s.
5. **Overhead finisher:** Root +1.5 / both arms 180° / Torso lean back 20°, then fwd 40° / Support none, then both.

## VFX palette
Two red blades: core #FFFFFF, body #FF3E43; saber trails as thin red Trails at both ends (doubling the arc). Dark-side Force effects are distortion and dark smoke, not red light. Keep his trails thinner than Vader's single heavy arcs.

## Counterplay
- X: T saber spin starts · A block (five hits) or back off.
- C: T hand raised at you · A break line of sight.
- V: T throw wind-up · A punish him while the saber is out.
- G: T must be targeted · A distance; break line before he locks.

## Cutscene beats (G)
1. Trigger: the first flurry cut. 2. Commit: Maul ignites the second blade with a snarl. 3. Displacement: an industrial reactor shaft with walkways and light walls (original design). 4. Escalation: spin cuts, a Force push into the wall, a flip over the victim. 5. Signature image: Maul crouched low, saber horizontal, both blades lighting his tattooed face (a texture). 6. Resolution: the leaping overhead strike. 7. Handback: knockdown; he twirls the saber and turns off one blade.

## Failure checklist
- [ ] His choke looks like Vader's.
- [ ] Spins have too few keys (wobble) or wrong axis.
- [ ] He fights with one blade end only.
- [ ] The cutscene copies the film's duel staging.

## Sources and what was read
- [Wookieepedia, Darth Maul](https://starwars.fandom.com/wiki/Darth_Maul): biography excerpts on his double-bladed lightsaber, acrobatics and Juyo (community wiki; text search of a long page).
- [Wookieepedia, Form VII](https://starwars.fandom.com/wiki/Form_VII): Description (community wiki).
- Vault: [hero note](../../SMASH%20Roster/Darth%20Maul.md), [Darth Vader note](../../SMASH%20Roster/Darth%20Vader.md), [earlier dossier](../../Quality%20Expansion/Characters/Darth%20Maul.md).

## Evidence limits and next exercise
No film footage watched. **Exercise:** record Maul's C and Vader's choke side by side; Maul's must be at least twice as fast with a throw.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Darth%20Maul.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Darth%20Maul.md) · [50 Luke Skywalker](50%20Luke%20Skywalker.md) · [85 Blade users family](85%20Family%20-%20blade%20and%20saber%20users.md)
