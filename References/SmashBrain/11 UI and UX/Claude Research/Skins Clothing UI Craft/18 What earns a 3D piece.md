---
title: What earns a 3D piece on a skin
tags: [skins, modeling, accessories, rules]
date: 2026-10-25
---
# What earns a 3D piece

## Purpose
A decision rule for which parts of a costume become meshes and which stay printed, following the owner's 2026-10-25 lantern-method rule.

## Mechanism
Riot treats skin changes as a bucket every discipline fills a little; overflow destroys clarity. On R6 the bucket is small: the box body is the canvas, so 3D pieces must earn their place by doing something print cannot. The lantern skins use 3D only for belt pouches, emblem, ring, cape and props.

A piece earns 3D if **at least one** is true:
1. It physically sticks out from the body in the real costume by more than a finger's width (belt pouches, shield, hammer, cape, holster, helmet wings).
2. It is the skin's focal emblem and must carry no printed letters (S, bat, lantern symbol: project contract says emblems with letter-like shapes are 3D pieces, not printed).
3. It changes the head silhouette (cowl, helmet, hair from catalog, goggles).
4. It is a signature prop the owner asked for (OG Cap's striped heater shield).

It must **stay printed** if it is a colour field, stripe, seam, muscle, flat glove or boot colour, piping or a thin panel that lies flat on the body.

## Size limits (original guidelines)
- Thin panels/cuffs/boot tops: at most ~0.1-0.15 stud proud of the box, and never covering more than one face's worth of the limb.
- Belt: ring around the torso box, 0.25-0.35 stud tall, pouches up to 0.25 stud deep.
- Emblem plates: up to 70% of torso front width, under 0.08 stud thick, slight bevel.
- Props: as large as the reference demands (shields, hammers), parented to the arm.
- Matte materials on large dark pieces (no glossy black).

## Application to SMASH
| Skin | 3D allowed | Stays printed |
|---|---|---|
| GL Batman | cowl (base), cape (base), belt with pouches, lantern emblem plate, ring, glove fins | black suit, green field, boot colour |
| OG Cap | helmet/cowl + goggles, striped heater shield, belt + pouches | stripes, star, suspenders (or thin 3D straps if they read better), rolled sleeves |
| OG Thor | winged helm, hair (catalog), cape, hammer, chest discs (thin) | chainmail, boot bands, trousers |
| Superman-Prime | S emblem plate, cape, belt buckle | gold suit, panel lines |
| KC Superman | S shield plate (black/red), cape | suit, belt colour |

## Failure checklist
- [ ] A limb or torso wrapped in a shell.
- [ ] Gloves/boots modelled as oversized cylinders or cubes.
- [ ] Pieces glossy or a colour not in the palette.
- [ ] Emblem printed with letter shapes instead of a 3D plate.
- [ ] More than ~6 accessories (clutter and performance).
- [ ] AI-look tell: chunky sci-fi armour kit bashed onto a comic hero.

## Sources
- Owner preferences 2026-10-25, skin construction method, `99 Vault Administration/Rules/Owner preferences.md`.
- `Blender/Absolute326/CONTRACT.md` (no text/logos in textures; emblems as 3D pieces).
- Riot clarity article (bucket), https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/. Official.

## Evidence limits
Stud sizes are original estimates from the inspected captures, not measured from the lantern models. Measure YellowBatman099's belt and emblem in Studio before treating them as limits.

## Next exercise
Measure the lantern skins' pieces (read-only inspection in a future Studio session) and replace the estimates.

Related: [INDEX](INDEX.md) · [Lantern method versus shell method](01%20Lantern%20method%20versus%20shell%20method.md) · [Emblems and the no-text rule](19%20Emblems%20symbols%20and%20the%20no-text%20rule.md)
