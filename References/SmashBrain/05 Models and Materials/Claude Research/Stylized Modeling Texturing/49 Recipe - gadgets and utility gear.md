---
title: Recipe - gadgets and utility gear
tags: [research, claude-campaign, track-o, recipe, gadgets, batman, props]
date: 2026-10-25
---
# Recipe - gadgets and utility gear

## Purpose
Build small hero gadgets (batarangs, grapple guns, utility-belt pouches, web shooters, smoke pellets) that read at tiny screen sizes and stay cheap.

## Mechanism
Small props occupy few pixels. Valve's guide: scale of detail is relative to the character's size in game, and detail that is too small becomes noise; larger areas with little detail read more clearly. So small gadgets need one bold shape, minimal surface detail, and a strong value or colour contrast against the hero.

Gadgets also often appear in two contexts: tiny in gameplay (thrown batarang, grapple fire) and large in cutscene close-ups. Build for the close-up silhouette, texture for the gameplay read.

## Application to Smash Universe
**Batarang**
- 2D bat outline (no letters, it's a shape) extruded 0.04 to 0.06 stud, beveled 1 segment on the outline; slight upward dihedral on the wings for a 3/4 read.
- Width 0.8 to 1.2 studs (oversized for readability when thrown).
- Origin at the centre (spins). Budget 150 to 400 tris.
- Matte black with a slightly lighter edge bevel so it reads against dark backgrounds; optional thin yellow accent per skin.

**Grapple gun**
- Pistol-grip block, barrel cylinder (24 segments), a claw hook head (3 or 4 tapered prongs).
- Origin at the grip. Budget 600 to 1,500 tris.
- Value: lighter barrel tip and hook, dark grip, so the firing direction is obvious (directionality, Valve).

**Utility belt and pouches** (lantern-method skins)
- Belt: ring around the torso box 0.25 to 0.35 stud tall, 0.05 to 0.1 stud proud.
- Pouches: beveled boxes 0.25 to 0.35 wide, up to 0.25 deep, flap as a separate slightly larger thin box; 6 to 8 pouches max.
- Buckle: emblem plate or rounded rectangle.
- One mesh with a palette atlas (belt colour, pouch colour, buckle metal). Budget 800 to 1,500 tris total.

**Web shooters, wrist gadgets**: thin bands around the 1 x 1 arm cross-section with a small boxed device on top; 0.05 to 0.1 stud proud; weld to the arm (follows the arm).

**Projectiles and effects**: smoke, webs, energy shots are non-mesh VFX; only the physical gadget is a mesh.

## Failure checklist
- [ ] Fine panel lines and screws that become noise.
- [ ] Batarang at real size, invisible in flight.
- [ ] Pouches deeper than 0.25 stud (bulky, AI-kit look).
- [ ] More than about 6 to 8 pouches.
- [ ] Gadget value matches the suit (merges).

## Sources
- [official] Valve, Dota 2 Character Art Guide (scale of detail, directionality), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read.
- [vault] E 18 What earns a 3D piece (belt and pouch sizes, accessory count). Read.
- [vault] Owner preferences (lantern method 2026-10-25; non-mesh VFX 2026-10-17). Read.

## Evidence limits
Sizes are proposals derived from R6 scale and Track E; existing Batman gadgets in SMASH were not measured.

## Next exercise
Inventory the gadget meshes already in the Batman folders (`Blender/Batman238`, `Batman257`, `Batman326Glide`) and compare their sizes to this recipe.

Related: [Track O index](INDEX.md) · [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md) · [Palette atlas texturing](37%20Palette%20atlas%20texturing.md) · [Shape language for hero props](20%20Shape%20language%20for%20hero%20props.md)
