---
title: Archetype taxonomy for the SMASH roster
tags: [research, combat, archetypes, kit-design, hero-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Archetype taxonomy for the SMASH roster

**Purpose:** give every hero a primary and secondary archetype so the roster has deliberate contrast. With 141 heroes on one R6 body, two heroes with the same archetype *and* the same element will feel like reskins.

## Mechanism

Fighting-game communities describe characters by their **game plan** (how they want the fight to go), not their powers. The wikis read for this track use the same words: Dustloop calls DBFZ Vegeta "rushdown" with a weak mid-range; the Marvel vs. Capcom wiki calls Doctor Doom "defense-oriented" with constant projectile poking, Ghost Rider a "hard-hitter with frightening reach" and no mobility, and Magneto a fast, fragile all-rounder. The archetype is a promise to the player about distance and risk.

## The SMASH archetype set (proposal)

| Archetype | Wants to be | Signature tools | SMASH weakness to keep |
|---|---|---|---|
| **Rushdown** | Close, attacking constantly | Fast M1, dash-strikes, mix-ups | Weak at range, short reach |
| **Zoner** | Far, controlling lanes | Projectiles, beams | Weak once caught, slow escape |
| **Trapper** | Mid, owning ground | Delayed mines, zones, summons | Weak in open chase |
| **Grappler** | Touching distance | Short grabs, throws, armour | Slow approach |
| **Counter** | Making you attack first | Parry/guard windows | Weak vs. patience and ranged |
| **Juggernaut** | Walking through you | Damage reduction, armour | Slow, big target |
| **Skirmisher** | Hit-and-run | Mobility, flight, pokes | Low health, falls off when cornered |
| **Duelist** | Weapon range (3–8 studs) | Sword/saber strings, deflects | Loses to long zoning |
| **Power-up** | Timing a buff | Transformation V | Weak during cooldown |
| **Puppet/Summoner** | Two places at once | Clones, projections, pets | Vulnerable body |

## The 42 heroes in this track

| Hero | Primary | Secondary |
|---|---|---|
| Scorpion | Rushdown | Trapper (fire) |
| Sub-Zero | Trapper | Zoner |
| Raiden | Skirmisher | Zoner |
| Predator | Trapper | Rushdown (ambush) |
| Terminator | Juggernaut | Grappler |
| Black Adam | Grappler | Zoner (warned bolts) |
| Shazam | Rushdown | Skirmisher |
| Sinestro | Zoner | Trapper |
| Supergirl | Skirmisher | Rushdown |
| Cyborg | Zoner (planted) | Juggernaut |
| Raven | Puppet | Zoner |
| Starfire | Zoner (volume) | Skirmisher |
| Doomsday | Juggernaut | Grappler |
| Martian Manhunter | Grappler (reach) | Skirmisher (phasing) |
| Red Hood | Zoner (pistols) | Rushdown (beatdown) |
| Harley Quinn | Trapper | Rushdown (chaos) |
| Poison Ivy | Trapper | Zoner |
| Joker | Trapper | Counter (decoy) |
| Reverse-Flash | Rushdown | Skirmisher |
| Venom | Grappler | Rushdown |
| Magneto | Zoner | Trapper |
| Storm | Zoner | Skirmisher |
| Cyclops | Zoner (lanes) | Counter (spacing) |
| Doctor Doom | Zoner | Trapper |
| Ghost Rider | Duelist (chain reach) | Grappler |
| Doctor Strange | Zoner | Counter (shield) |
| Vegeta | Power-up | Rushdown |
| Sasuke | Duelist | Skirmisher (swap) |
| Itachi | Trapper | Puppet (crows) |
| Ichigo | Duelist | Power-up |
| Monkey D. Luffy | Rushdown (long reach) | Grappler |
| Kakashi | Counter (copy) | Rushdown |
| Madara | Counter (fan) | Zoner |
| Saitama | Juggernaut (one-hit) | Rushdown |
| Garou | Counter | Rushdown |
| Link | Duelist | Trapper (bombs) |
| Mario | Rushdown | Counter (cape) |
| Sonic | Skirmisher | Rushdown |
| Bowser | Juggernaut | Grappler |
| Darth Maul | Duelist | Rushdown |
| Luke Skywalker | Duelist | Counter (deflect) |
| Shadow | Skirmisher | Power-up |

## Collision rule
Two heroes may share a primary archetype only if their **element, displacement direction or timing signature** differs (see [05 Colour language](05%20VFX%20colour%20language%20and%20collisions.md) and the [roster matrix](90%20Roster%20differentiation%20matrix.md)).

## Failure checklist
- [ ] A hero has no stated weakness, so the archetype is just "strong".
- [ ] Every flier is a Skirmisher-Zoner with the same beam.
- [ ] An archetype is chosen from powers ("has lightning") instead of game plan.
- [ ] The weakness is removed during balance passes, flattening the roster.

## Sources and what was read
- [Dustloop DBFZ Vegeta](https://www.dustloop.com/w/DBFZ/Vegeta): archetype and weakness wording.
- Marvel vs. Capcom wiki gameplay sections via the Fandom API: [Magneto](https://marvelvscapcom.fandom.com/wiki/Magneto), [Doctor Doom](https://marvelvscapcom.fandom.com/wiki/Doctor_Doom), [Ghost Rider](https://marvelvscapcom.fandom.com/wiki/Ghost_Rider), [Storm](https://marvelvscapcom.fandom.com/wiki/Storm), [Doctor Strange](https://marvelvscapcom.fandom.com/wiki/Doctor_Strange) (community wiki; leads).
- Vault: DuelCatalog158 style lines in each hero note.

## Evidence limits and next exercise
Assignments are my design judgment, not playtest results. **Exercise:** play-label 10 heroes blind (watch only their kit icons and ranges) and see if testers name the same primary archetype.

Related: [Track index](INDEX.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md) · [07 Counterplay grammar](07%20Counterplay%20grammar.md)
