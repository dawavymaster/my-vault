---
title: VFX colour language and colour collisions across the roster
tags: [research, vfx, colour, nonmesh, hero-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# VFX colour language and colour collisions across the roster

**Purpose:** in a free-for-all, players identify an incoming threat by colour and shape before they see who threw it. Eight heroes in this track throw lightning, seven throw fire and six glow green. This note assigns each a **core / body / edge** palette and a **shape signature**, so two blue lightnings are never the same effect.

## Mechanism
- Readable effects separate **value** (bright core, mid body, dark or saturated edge) from **hue**. Track D's [value and colour hierarchy](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/04%20Value%20and%20colour%20hierarchy.md) and [shape language](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/02%20Shape%20language%20for%20effects.md) give the rules; this note applies them roster-wide.
- When hue collides, change **shape** (branching vs. blade vs. sheet), **source** (sky vs. hand vs. eyes vs. ground) and **motion** (sustained vs. burst vs. crawl).
- All of this is built from ParticleEmitters, Beams, Trails and flipbooks ([owner rule 2026-10-17](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)).

## Palette assignments (proposals, hex)

Core = hottest/brightest; Body = main colour; Edge = rim or smoke.

### Lightning family
| Hero | Core | Body | Edge | Shape and source signature |
|---|---|---|---|---|
| Raiden | #FFFFFF | #BDEBFF | #3E7BD6 | Thick branching bolts that strike *down* from the sky or arc from both palms; lightning orbs |
| Black Adam | #FFF6D0 | #FFC93A | #2A2A2A storm cloud | Bolts called down onto a warned **gold ground mark**; black cloud first |
| Shazam | #FFFFFF | #FFF0B0 | #FFB000 | Bolt strikes **himself** then spreads; chest-emblem flash; short crackle on fists |
| Storm | #FFFFFF | #D9ECFF | #4A5566 cloud and rain | Weather comes first (cloud, wind, rain), lightning last |
| Sasuke | #F2F6FF | #8FB2FF | #6A3FD0 | Long straight **spear/blade** of lightning, chirping sparks at the hand |
| Kakashi | #FFFFFF | #CFE8FF | #5A8FD8 | Compact ball/blade **in the hand**, dense chirp; never a long spear |
| Reverse-Flash | #FFE0E0 | #FF2B2B | #5A0000 | Jagged horizontal streaks along running paths |
| Cyborg (not lightning) | #FFFFFF | #A8EEFF | #2D6FA0 | Concentric **sound rings** in a beam, no branching |

### Fire family
| Hero | Core | Body | Edge | Signature |
|---|---|---|---|---|
| Scorpion | #FFF2B0 | #FF8A1F | #3A1206 smoke | Hellfire rises from **floor portals**; skull-breath cone |
| Ghost Rider | #FFF7D6 | #FF9A2E | #1A1A1A plus bone-white embers | Fire clings to **chain and skull**; trails behind the bike |
| Mario | #FFFFFF | #FF5A2A | #C81E1E | Round **cartoon fireballs** that bounce; clean, no smoke |
| Bowser | #FFE7A0 | #FF7A1A | #4A2410 | Wide breath **stream**, heavy smoke |
| Madara | #FFE3B0 | #EB633F | #5A1A0A | Rolling **wall** of fire |
| Itachi (fire stars) | #FFE9C8 | #FF6A3A | #2A0A0A | Small curving stars; Amaterasu is **black** (#0A0A0A body, #B0122A rim) |
| Kakashi (fireball) | #FFF0C0 | #FF8040 | #6A2A10 | Single large sphere from the mouth |

### Green family
| Hero | Core | Body | Edge | Signature |
|---|---|---|---|---|
| Starfire | #F4FFE8 | #8DFF63 | #2E8B1E | Starbolts: bright **round orbs** with flame tails; hair trails fire |
| Poison Ivy | #FFF6A0 pollen | #4FBF4A | #2A5A20 leaves | **Organic**: leaves, pollen, petals, vines; no glow sheen |
| Doctor Doom | #E8FFF0 | #3FD97A | #0E3A24 | **Runic circles** and plasma lances; armour-metal sparks |
| Martian Manhunter | #E0FFF4 | #63E5A8 | #1E5A44 | Psychic **ripples**; eyes glow red (#FF2A2A) as the accent |
| Predator | #FFFFFF | #8FD8FF plasma | #FF1A1A tri-dot laser | Plasma is blue-white; green belongs to his blood, not his effects |
| Luke | #FFFFFF | #6CEA71 saber | — | The saber blade only; Force effects are colourless air ripples |
| Link | #FFFFFF | #7FE0FF light beam | #2A6AD0 bomb glow | Blue Sheikah tech, not green |

### Red and dark family
| Hero | Core | Body | Edge | Signature |
|---|---|---|---|---|
| Cyclops | #FFE0E0 | #FF2F3E | #7A0010 | Wide **rectangular** visor beam |
| Supergirl heat vision | #FFFFFF | #FF4A2A | #8A1000 | **Twin thin** eye beams that scar the ground |
| Darth Maul | #FFFFFF | #FF3E43 | — | Two saber blades; dark-side effects are smoke, not colour |
| Shadow | #FFE0E0 | #F73D43 | #1A0000 | Chaos energy: **spear shards** and a nova; gold for Chaos Spear tips |
| Terminator plasma | #FFFFFF | #6FB8FF | #1E3A6A | Blue plasma bolts; red is only the eye |
| Red Hood | #FFF6C0 muzzle | #F34746 hood accent | — | Muzzle flashes and smoke; minimal energy |
| Raven | #F0E6FF | #9C5CF6 | #0E0618 | **Shadow ravens** and black hands; red eyes accent |
| Magneto | #F5E6FF | #BA5AF5 | #3A1A4A | Metal debris carries the shape; purple is a thin field shimmer |
| Vegeta | #FFFFFF | #A26BFF Galick, #FFD84A Super Saiyan | #3A1A7A | Beams from **cupped hands at the hip** |
| Sinestro | #FFFFF0 | #FFCD2B | #6A4A00 | Yellow constructs (see the open question below) |
| Joker | #E8FFE0 gas | #7ADA4A gas | #A96AEA confetti | Gas clouds and toys, never beams |
| Venom | #FFFFFF teeth | #1A1A24 symbiote | #9D97C7 sheen | Mostly **black matter** with a cool sheen |

## Collisions and how they're resolved
- **Raiden, Kakashi, Sasuke** (blue lightning): source and length differ: sky-to-ground, hand-held compact, long straight spear.
- **Black Adam and Shazam** (gold lightning): Adam's lands on a warned mark under a black cloud; Shazam's strikes himself and pulses out.
- **Starfire, Ivy, Doom** (green): orb vs. organic vs. runic geometry.
- **Raven, Magneto, Vegeta** (purple): shadow creatures vs. metal debris vs. hip-charged beam.
- **Cyclops, Supergirl, Reverse-Flash, Maul, Shadow** (red): rectangle beam vs. twin thin beams vs. ground streaks vs. blades vs. shards.

## Open question for the owner
Sinestro's moves are yellow lantern **constructs**. The 2026-10-17 rule exempts only *Green Lantern* constructs from the non-mesh rule. Until the owner extends the exemption, packets treat Sinestro's constructs as non-mesh (beam outlines plus particle fill).

## Failure checklist
- [ ] Two heroes in one family share core, body and shape.
- [ ] Brightness is pushed until every effect is white (hue lost).
- [ ] A hero's UI colour (hero-note RGB) is used as the VFX colour without checking collisions.
- [ ] Predator's effects are green just because his note's UI colour is green.
- [ ] Any flipbook contains letters or words.

## Sources and what was read
- Injustice wiki special-move descriptions via the Fandom API ([Black Adam](https://injustice.fandom.com/wiki/Black_Adam), [Shazam](https://injustice.fandom.com/wiki/Shazam), [Starfire](https://injustice.fandom.com/wiki/Starfire), [Raven](https://injustice.fandom.com/wiki/Raven)).
- Mortal Kombat wiki signature-move sections ([Hanzo Hasashi](https://mortalkombat.fandom.com/wiki/Hanzo_Hasashi), [Raiden](https://mortalkombat.fandom.com/wiki/Raiden), [Predator](https://mortalkombat.fandom.com/wiki/Predator)).
- Narutopedia ability sections ([Sasuke](https://naruto.fandom.com/wiki/Sasuke_Uchiha), [Itachi](https://naruto.fandom.com/wiki/Itachi_Uchiha), [Kakashi](https://naruto.fandom.com/wiki/Kakashi_Hatake)).
- Vault: hero-note UI colours; track D notes 02 and 04.
- All wikis are community sources; colour hex values are my proposals, not sampled from footage.

## Evidence limits and next exercise
No footage was colour-sampled in this track. **Exercise:** render the eight lightning heroes' X effects side by side from the gameplay camera at 30 studs, greyscale the capture, and check that each is still identifiable by shape alone.

Related: [Track index](INDEX.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md) · [Lightning recipe (track D)](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/38%20Recipe%20lightning.md) · [Ice recipe (track D)](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/39%20Recipe%20ice%20and%20frost.md) · [80 Lightning family](80%20Family%20-%20lightning%20users.md)
