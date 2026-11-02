---
title: "Dust over metal without turning everything metallic"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Dust over metal without turning everything metallic

Roblox PBR separates metalness from roughness and base color. [Official material-map roles](https://create.roblox.com/docs/art/modeling/surface-appearance).

Kahndaq's newer direction is gritty, dusty and restrained, with gold as an accent. A gold object covered in dust should not be treated as one uniformly shiny gold surface. Decide which regions reveal metal and which regions are visually covered by a nonmetallic layer. The color, roughness and metalness interpretation should agree on that boundary.

Use wear patterns that follow exposure and handling. Raised edges may reveal the underlying material while sheltered recesses accumulate dirt. Avoid applying the same dirt mask equally to every map without examining its meaning. A dark color patch alone may read as tarnish or shadow; a rougher nonmetallic covering can communicate dust more clearly when the lighting changes.

The failure case is an entire dusty statue shimmering like polished foil, or a gold trim strip becoming dull brown because every material distinction was flattened into one color texture. For future validation, compare clean, partially covered and heavily covered regions under a neutral rotating light. Check that the transition still reads at gameplay distance and in the actual map palette. Review the amount of visible gold against the owner's newer preference rather than the older gold-heavy brief. Keep the source masks editable and document which represent coverage, wear or material identity, allowing art-direction revisions without repainting every map independently.

Related: [Discipline index](INDEX.md) · [Keeping lighting out of the base-color map](Keeping%20lighting%20out%20of%20the%20base-color%20map.md) · [Roughness variation at the scale of the material](Roughness%20variation%20at%20the%20scale%20of%20the%20material.md) · [Atlas grouping and material splits as a production tradeoff](Atlas%20grouping%20and%20material%20splits%20as%20a%20production%20tradeoff.md)

## Sources and evidence scope

- [Roblox - PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance)
