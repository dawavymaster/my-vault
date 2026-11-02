---
title: "Mirrored UVs and asymmetric normal details"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Mirrored UVs and asymmetric normal details

Roblox texture specifications identify OpenGL tangent-space normal maps as the supported normal-map format. [Official texture specification](https://create.roblox.com/docs/art/modeling/texture-specifications).

Mirroring can save SMASH texture space, but it should be a deliberate material decision. Symmetric fabric color may tolerate shared islands; a unique scratch, lettering or directional emblem may not. A mirrored surface can also expose tangent or normal interpretation differences, so judge the imported lighting response instead of assuming a symmetric color map proves the whole material is correct.

Separate regions that need identity from regions that can repeat. A hero prop's recognizable face may use unique space while its hidden sides share texture. For architecture, vary a few visible wear masks rather than giving every repeated module a completely unique atlas. This preserves efficiency without making every doorway display the same conspicuous damage mark.

The failure case is raised detail appearing recessed on one side, or a readable symbol becoming backward after mirroring. Another is identical grime patterns repeating across the entire arena and revealing the modular construction. For future validation, use an asymmetric diagnostic normal pattern and a moving light on both halves of the imported object. Compare the source and target tangent interpretation before manually inverting channels. Review color, normal and roughness separately. Record whether overlap is intentional and which regions must remain unique, so a later atlas repack does not silently destroy character-specific asymmetry or introduce an unexplained shading seam.

Related: [Discipline index](INDEX.md) · [UV seams chosen for material flow and visibility](UV%20seams%20chosen%20for%20material%20flow%20and%20visibility.md) · [UV padding that survives distant views](UV%20padding%20that%20survives%20distant%20views.md) · [Bake cages that avoid detail from neighboring surfaces](Bake%20cages%20that%20avoid%20detail%20from%20neighboring%20surfaces.md)

## Sources and evidence scope

- [Roblox - Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
