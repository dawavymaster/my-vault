---
title: "Keeping lighting out of the base-color map"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Keeping lighting out of the base-color map

Roblox's PBR guide distinguishes base color from lighting and other surface properties. [Official material guidance](https://create.roblox.com/docs/art/modeling/surface-appearance).

A SMASH material should not need one specific light direction to look plausible. Strong painted highlights or shadows in the base-color map can fight the actual Gotham or Metropolis lighting, making a surface look dirty, metallic or sunlit for the wrong reason. Reserve base color for the material's color variation and place other information in the appropriate supported maps after verifying the pipeline.

This does not prohibit artistic stylization. A deliberate painted accent can support the game's comic-realistic direction, but it should be identifiable as an art choice rather than accidental baked illumination. Compare the material under neutral light before deciding how much stylization it needs. Keep the physical material distinction readable: dusty plaster, worn metal and fabric should not all derive their identity from a painted dark-to-light gradient.

The failure case is a Kahndaq wall with a bright left edge that remains bright when the scene light comes from the right. Another is metallic-looking fabric caused by a glossy highlight painted into its color texture. For future validation, rotate the light and object independently, then compare day and night contexts. Disable individual maps to locate the source of a suspicious response. Record intentional stylized color accents separately from baked lighting artifacts so a later correction does not erase approved art direction while repairing the material structure.

Related: [Discipline index](INDEX.md) · [Bake cages that avoid detail from neighboring surfaces](Bake%20cages%20that%20avoid%20detail%20from%20neighboring%20surfaces.md) · [Roughness variation at the scale of the material](Roughness%20variation%20at%20the%20scale%20of%20the%20material.md) · [Dust over metal without turning everything metallic](Dust%20over%20metal%20without%20turning%20everything%20metallic.md)

## Sources and evidence scope

- [Roblox - PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance)
