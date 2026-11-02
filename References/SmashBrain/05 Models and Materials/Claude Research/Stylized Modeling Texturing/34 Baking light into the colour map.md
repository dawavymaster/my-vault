---
title: Baking light into the colour map
tags: [research, claude-campaign, track-o, texturing, baking, hand-painted, valve]
date: 2026-10-25
---
# Baking light into the colour map

## Purpose
Adapt Valve's Dota 2 light-baking recipe into a Blender-only, scriptable pipeline that gives SMASH props a hand-painted, readable look from a modest effort.

## Mechanism
Valve's recipe, in its own order (paraphrased):
1. Start from the base colour.
2. Bake an **ambient occlusion** map and multiply it over the base at about 80% opacity.
3. Render a **point-light map**: a couple of white point lights, no AO, no cast shadows, ideally capturing specular highlights. Often several lights in different positions, blended. It captures more sculptural form than AO and provides the top-to-bottom light-to-dark gradient.
4. **Clamp the shadows** in the light map so it doesn't over-darken: a mid-grey (about RGB 90) screen layer at about 85% over it.
5. Blend the light-map group over the AO result in **soft light** at 100%. That is the underpainting.
6. Paint colour on top in **overlay** at about 80%. Duplicate the colour group as **lighten** at about 30% and **darken** at about 50% to control highlights and shadows separately; clamp extremes so blend modes don't blow out colours.
7. Add large, crisp **graphic patterns** with masked layers for legibility.
8. Final pass: eye highlights (characters), strengthen the value gradient, adjust saturation.

Why it works: the light map is a "sculpture in greyscale" that the colour sits on, so form reads under weak or flat lighting; AO grounds crevices.

## Application to Smash Universe
Blender translation (headless, scriptable; see [Automated bake and composite pipeline](71%20Automated%20bake%20and%20composite%20pipeline.md)):
1. UV the low-poly prop with padding.
2. **AO bake** (Cycles, bake type Ambient Occlusion, margin 8 px at 1024).
3. **Light bake**: Cycles bake type Diffuse with Direct only and Color off, under two or three point lights placed above-front and above-side, shadows disabled per light; or bake Combined with a plain white material. This yields a greyscale form-light map.
4. **Gradient**: generate a vertical gradient in object space (light at top, dark at bottom) with a Gradient Texture on Generated coordinates; bake it as Emit. Valve's guide uses the gradient to focus the eye upward; for props, "top" means the end that should draw attention (Mjolnir's head, a sword's guard).
5. **Composite** in Blender's compositor or with Python/Pillow: base x AO (80%), soft-light the clamped light map, overlay the gradient lightly.
6. Paint or mask graphic shapes (stripes, star, emblem silhouettes) as flat colour layers with crisp edges. No text.
7. Export one ColorMap; set the MeshPart Material to SmoothPlastic or a matching base, or add a roughness map for metal parts.

Keep cast shadows out of all bakes. Roblox's own lighting adds them, and baked cast shadows look wrong when the prop moves (a held weapon rotates constantly).

## Failure checklist
- [ ] Cast shadows baked into a held weapon's texture.
- [ ] AO at 100% making crevices black.
- [ ] Light map unclamped, crushing darks.
- [ ] No gradient, so the prop reads flat.
- [ ] Bake margin zero (seam lines at distance).
- [ ] Composite blew saturated colours past the palette.

## Sources
- [official] Valve, Dota 2 Workshop: Color Texture Light Baking, https://help.steampowered.com/en/faqs/view/60E5-5E13-712C-5315. Read in full (page body extracted from embedded data): every step and opacity value above.
- [official] Valve, Dota 2 Character Art Guide (value gradient), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read in full.
- [official] Blender manual, Render Baking, https://docs.blender.org/manual/en/latest/render/cycles/baking.html (bundled copy). Read: bake types, influence toggles, selected-to-active, cage.
- [community wiki] Polycount, GradientMapping (vertical gradient baking reference to Dota), http://wiki.polycount.com/wiki/GradientMapping. Read.

## Evidence limits
Valve's values were tuned for Dota's renderer and art; SMASH values need tuning in Roblox lighting. The Blender translation is untested.

## Next exercise
Run the pipeline on the Mjolnir blockout, then compare the composite with a flat-colour version in an arena capture.

Related: [Track O index](INDEX.md) · [Hand-painted versus PBR on Roblox](33%20Hand-painted%20versus%20PBR%20on%20Roblox.md) · [Value structure for props and weapons](35%20Value%20structure%20for%20props%20and%20weapons.md) · [Studio lessons - Valve Dota readability](66%20Studio%20lessons%20-%20Valve%20Dota%20readability.md)
