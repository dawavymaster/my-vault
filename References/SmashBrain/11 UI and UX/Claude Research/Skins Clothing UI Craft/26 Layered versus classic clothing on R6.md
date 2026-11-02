---
title: Layered versus classic clothing on R6
tags: [clothing, layered, classic, r6, trade-offs]
date: 2026-10-25
---
# Layered versus classic clothing on R6

## Purpose
Settle why SMASH skins use classic Shirt/Pants plus small rigid pieces, not layered clothing.

## Mechanism
- **Classic clothing**: a 585 x 559 image mapped onto the box faces of the body. Works on blocky R6. Cheap, crisp, perfect for printed comic suits. No silhouette change.
- **Layered clothing**: a single mesh up to 4k triangles with inner and outer cages, weighted to an **R15 armature**, deforming over any body. Changes silhouette, stacks with other layers.
- **Rigid accessories**: single meshes welded to attachments (hair, hats, belts, emblem plates).

| Factor | Classic | Layered | Rigid pieces |
|---|---|---|---|
| R6 support | yes | not documented; requires R15 rig | yes |
| Silhouette change | none | yes (can bulk up) | local |
| Comic print look | excellent | depends on texture | n/a |
| Owner preference | praised (lantern) | n/a | small pieces praised; shells rejected |
| Cost | tiny image | mesh + cages + skinning | mesh |

## Application to SMASH
- All SMASH bodies are blocky R6 (owner 2026-10-24). Use classic clothing for the suit, rigid accessories for the 0-6 pieces, catalog hair as a rigid accessory.
- Do not try layered jackets or capes on R6. Capes stay as the project's existing cape pieces.
- Absolute Batman's "bulk from shells" (2026-10-24 contract) is superseded for new skins by the 2026-10-25 lantern rule; review it if Absolute Batman is revisited.

## Failure checklist
- [ ] Proposing layered clothing for an R6 skin.
- [ ] Making a rigid mesh that imitates a layered jacket (that is a shell).
- [ ] Ignoring that the classic image is the main art surface.

## Sources
- Layered clothing specs, https://create.roblox.com/docs/art/accessories/clothing-specifications (read). Official.
- Classic clothing, https://create.roblox.com/docs/art/classic-clothing (read). Official.
- Rigid accessory specs, https://create.roblox.com/docs/avatar/rigid-accessories/specifications (read). Official.
- Search summaries from community pages (classic = R6 format; layered needs R15): cyberpost and similar. Low-quality leads; one fandom page contradicts. Not relied on.
- Owner preferences 2026-10-24/25.

## Evidence limits
R6 + layered behaviour is inferred from the R15 armature requirement, not from an explicit official statement.

## Next exercise
None needed unless the owner asks for R15; then test one layered item on an R6 rig in a private place.

Related: [INDEX](INDEX.md) · [Classic clothing template anatomy](09%20Classic%20clothing%20template%20anatomy.md) · [What earns a 3D piece](18%20What%20earns%20a%203D%20piece.md)
