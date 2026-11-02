---
title: Starfire combat identity packet
tags: [research, hero-identity, combat, starfire, dc, injustice]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Starfire combat identity packet

**Purpose:** Starfire is joyful, fiery and relentless: a **volume zoner** who fills the air with starbolts and then dives in. Archetype: Zoner (volume) / Skirmisher.

## Identity anchor
DC's page: Koriand'r of Tamaran draws her power from the sun and refuses to let her suffering crush her spirit ([dc.com](https://www.dc.com/characters/starfire)). Injustice 2 specials: **Starblast** (a straight ultraviolet projectile, 6 damage), **Tamaranean Charge** (flies at the opponent striking with blazing hair), **Burning Desire** (a hair strike), **Star Dust** (three star projectiles at three ranges), **Shooting Star** (beams from her hands). Her trait **Tamaranean Gift / Starbolt** fires up to four bolts. Her super blasts the opponent into space and ends with a supernova. Source: [Injustice wiki, Starfire](https://injustice.fandom.com/wiki/Starfire).

## Stance and body language
Floating, open, expressive; hair is a weapon and a trail. Her hands alternate (left, right, left) like a boxer throwing light. Bright smile, wide gestures; fierce when angry (eyes glow green).

## Current SMASH kit (pre-scale)
X Starbolt Volley (five homing bolts, alternating hands, 5.5 each, 10 s) · C Solar Dive (up then dive on a point, 26, knockdown within 8, 13 s) · V Eye Beams (twin green beams sweep 0.9 s, five ticks of 5, 15 s) · G Supernova (rise, gather a sphere 1.3 s with 30% damage reduction, radial nova 46, knockdown within 16, 28 s) · RMB Tamaranean Flight.

**Rule audit:** C knockdown conflicts; becomes an outward push.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Boxer family with glowing fists and a hair whip on hit 4 (a hair-strike nod to Burning Desire, purely visual). |
| X | **Rhythm:** five bolts alternating hands, each with a little body twist. Counting rhythm (L-R-L-R-L) is audible and visible. |
| C | Shoots up, hangs 0.2 s, dives; the landing bursts green fire outward (push). |
| V | Eyes glow then twin beams sweep; distinct from Supergirl by colour and by sweeping wide rather than tracking. |
| G | Rises, gathers a blinding sphere, then nova. |
| RMB | Kicks off trailing fire from her hair. |

## Pose ledger ideas (R6)
1. **Float idle:** Root +0.4 / Torso lean fwd 5° / arms 40° side, fists glowing / legs trailing −10° / Support none.
2. **Bolt L:** Torso yaw TT 25° (left shoulder forward) / L arm 95° fwd / R arm 50° back / Hold 2f.
3. **Bolt R:** mirror of 2.
4. **Dive:** Torso lean fwd 70° / both arms 160° fists forward / legs straight back.
5. **Nova gather:** Root +2 / both arms 120° spread / Head up 15° / Hold 1.3 s with growing light.

## VFX palette
Core #F4FFE8, body #8DFF63, edge #2E8B1E. Starbolts are round with short flame tails; hair trail is a Trail with an orange-red flame gradient (#FF6A2A to #FFB040), the one warm accent that marks her apart from other green heroes.

## Counterplay
- X: T alternating windups · A block or break line (homing is weak per bolt).
- C: T she shoots up first · A move away from the aim point during the 0.2 s hang.
- V: T eyes glow · A move with the sweep, not against it.
- G: T 1.3 s gather · A leave 16 studs or interrupt (she takes reduced damage, so leaving is better).

## Cutscene beats (G)
1. Trigger: the nova catches the victim. 2. Commit: Starfire's eyes flare green; her hair lifts like fire. 3. Displacement: space, Tamaran's sun in frame. 4. Escalation: starbolt barrage from left and right hands, then eye beams. 5. Signature image: her silhouette in front of the sun with hair streaming. 6. Resolution: supernova. 7. Handback: knockdown, green embers falling.

## Failure checklist
- [ ] Her starbolts look like Doctor Doom's plasma or Ivy's spores.
- [ ] The hair trail is a static mesh.
- [ ] C knocks down.
- [ ] Bolts fire from the same hand every time (loses the rhythm).

## Sources and what was read
- [Injustice wiki, Starfire](https://injustice.fandom.com/wiki/Starfire): Special Moves with damage values, Other Moves, Character Trait, Super Move (community wiki).
- [dc.com Starfire](https://www.dc.com/characters/starfire): meta description (official).
- Vault: [hero note](../../SMASH%20Roster/Starfire.md), [earlier dossier](../../Quality%20Expansion/Characters/Starfire.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** block the five-bolt X with alternating arms at the catalog contact rate and check it doesn't look like twitching (keep 2-frame holds on each extension).

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Starfire.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Starfire.md) · [88 Beam users](88%20Family%20-%20beam%20users.md) · [05 Colour language](05%20VFX%20colour%20language%20and%20collisions.md)
