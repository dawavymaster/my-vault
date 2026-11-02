---
title: "Texture pass baking without accidental lighting"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Texture pass baking without accidental lighting

**Source basis:** The consulted Blender 4.5 manual documents bake pass selection and target-image setup. The texture-information contract below is an additional production requirement. [Blender 4.5 LTS Cycles baking](https://docs.blender.org/UATEST/manual/en/4.5/render/cycles/baking.html)

[Roblox’s material guide](https://create.roblox.com/docs/art/modeling/surface-appearance) advises keeping ordinary albedo largely free of baked lighting. Deliberately prelit effect imagery needs a different declared purpose.

An AI can generate a convincing material preview while exporting the wrong information into a texture. A baked highlight in an albedo map can make a surface appear lit from two directions when the game adds its own lighting. Decide what each output map represents before baking: base color, surface orientation, roughness, opacity or intentionally prelit effect imagery. A stylized particle texture may deliberately contain painted value structure, but that is different from a PBR surface whose lighting should remain responsive.

Prepare a bake specification with source objects, target mesh, UV layout, image dimensions, selected pass and color-space expectations. Keep the target image unambiguous. A script should report which image received the bake and which objects contributed, rather than relying on whatever was previously active. Where the effect uses a rendered image sequence instead of a surface bake, state that distinction explicitly. The two workflows produce different assets and answer different visual questions.

The failure is a successful bake command that writes into the wrong image or includes lighting that was intended only for the preview. Another is a normal map interpreted with an incompatible convention or color treatment, making detail look inverted. Do not assume that a pretty Blender render proves correct target-engine material setup. Verify the supported maps and import behavior from current Roblox documentation, and inspect the actual exported files. The installed application version and project material pipeline remain dependencies until checked.

For a proposed validation, render the exported material under several neutral light directions and compare it with the source. Inspect each map independently, including transparent regions and UV seams. Use a flat-color diagnostic material to distinguish geometry errors from texture errors. Keep the bake configuration and exported image hash with the manifest so a later assistant can identify accidental rebakes. If the intended effect is deliberately prelit, document its camera and lighting envelope instead of pretending it is physically general. The acceptance decision concerns whether the texture carries the intended information, not whether the bake operation returned success.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Simulation caches and baked output provenance](Simulation%20caches%20and%20baked%20output%20provenance.md) · [Flipbook temporal sampling and atlas assembly](Flipbook%20temporal%20sampling%20and%20atlas%20assembly.md) · [Generated concepts versus approved runtime textures](Generated%20concepts%20versus%20approved%20runtime%20textures.md) · [Existing study: Lighting responses for Gotham and Metropolis effects](../../Development%20Studies/VFX%20production/Lighting%20responses%20for%20Gotham%20and%20Metropolis%20effects.md)
