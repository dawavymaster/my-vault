---
title: Emissive masks versus Neon
tags: [research, claude-campaign, track-o, emissive, neon, glow, materials]
date: 2026-10-25
---
# Emissive masks versus Neon

## Purpose
Choose how a prop's glowing parts are made (lantern lenses, ring gems, eye lenses, tech lights) and keep the boundary with VFX clear.

## Mechanism
Two built-in ways to make a surface glow:
- **Neon material** on a part or MeshPart: the whole part glows in its Color and contributes to bloom. Simple, but all or nothing for that part, so glowing details need a separate mesh (extra draw call).
- **SurfaceAppearance emissive mask** (`EmissiveMaskContent`, `EmissiveTint`, `EmissiveStrength`): a greyscale mask says where on the mesh it glows and how much. One mesh can have glowing and non-glowing areas. For Marketplace avatar items strength must stay between 0 and 40; any emissive body part makes the whole avatar count as emissive; 2D clothing doesn't support emissive.

The owner's VFX rule (2026-10-17) separates two things: effects (energy, auras, beams, light, fire) must be non-mesh VFX, except Green Lantern constructs, which stay mesh. Physical objects (props, costume pieces) stay mesh. A glowing gem on a physical ring is a property of a physical object; the light pouring out of it during an ability is VFX.

## Application to Smash Universe
| Glow | Method | Notes |
|---|---|---|
| GL ring gem, power battery lens | Emissive mask on the ring/lantern mesh | Pulse with a script tweening `EmissiveStrength` only if testing shows it works at runtime; else layer a non-mesh glow particle |
| GL constructs (fists, walls, titan) | Mesh with Neon or emissive, per existing GL work | GL-only mesh exception |
| Eye lenses (GL white lenses recessed inside the mask, owner 2026-10-24) | Emissive mask or a light-coloured SmoothPlastic lens | Must sit inside the mask openings |
| Tech lights on gadgets (grapple gun LED) | Emissive mask | Small, so no separate mesh |
| Lightning on Mjolnir, Prime's golden glare, auras | Non-mesh VFX (particles, beams, trails) | Not part of the prop texture |
| Arena light sources (lamps, braziers) | Emissive mask on the lamp glass + a real Light object | Fire itself is animated non-mesh VFX (owner) |

Notes:
- The SurfaceAppearance page says its properties generally can't be changed by script at runtime, except Color tinting; check the API before planning an emissive pulse. A safe alternative is a separate tiny Neon part whose transparency or colour is tweened.
- Keep emissive areas small. Valve's saturation rule applies to glow even more: small bright spots focus attention, large ones flatten the image.
- Bloom settings differ per arena; check glow in the target Lighting.

## Failure checklist
- [ ] A whole prop set to Neon when only a lens should glow.
- [ ] A lightning or aura effect modelled as a mesh (breaks the owner's non-mesh rule) on a non-GL hero.
- [ ] Emissive animation planned without confirming runtime support.
- [ ] Glow so large it washes out the hero's silhouette.
- [ ] Emissive strength over 40 on an item intended for the Marketplace.

## Sources
- [official] Roblox, PBR textures (emissive mask, tint, strength, Marketplace limits, runtime change limits), https://create.roblox.com/docs/art/modeling/surface-appearance. Read in full.
- [official] Roblox, SurfaceAppearance API, https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance. Read the downloaded markdown in part.
- [vault] Owner preferences 2026-10-17 (non-mesh VFX except GL), 2026-10-24 (GL lenses recessed), 2026-10-11 (animated fire). Read.

## Evidence limits
The API markdown says most SurfaceAppearance properties cannot be modified by scripts, but lists `EmissiveStrength` (and `Color`) as ReadWrite with no write security restriction, which suggests a script can pulse it. That reading was not run. Neon bloom behaviour was not tested in SMASH arenas.

## Next exercise
Run a 10-second `EmissiveStrength` tween on a test ring in a scratch place and confirm it updates visibly on a client.

Related: [Track O index](INDEX.md) · [Recipe - power rings and lanterns](50%20Recipe%20-%20power%20rings%20and%20lanterns.md) · [SurfaceAppearance maps and alpha modes](04%20SurfaceAppearance%20maps%20and%20alpha%20modes.md) · [Glow metallic and special suits](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/21%20Glow%20metallic%20and%20special%20suits.md)
