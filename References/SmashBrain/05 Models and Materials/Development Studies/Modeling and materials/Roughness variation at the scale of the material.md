---
title: "Roughness variation at the scale of the material"
tags: [development, art, modeling-and-materials]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Roughness variation at the scale of the material

PBR textures provide separate controls for color, roughness and reflectivity. [Roblox PBR reference](https://create.roblox.com/docs/art/modeling/surface-appearance).

SMASH roughness detail should explain how the surface was made and used. Broad polished contact areas, medium worn edges and fine surface grain can coexist, but they should not all have equal contrast. A uniform high-frequency noise map often makes every object sparkle or look wet, especially while the camera moves. Judge roughness through moving highlights, not only through a still texture thumbnail.

For a worn metal railing, repeated hand contact might create broad smoother regions while exposed edges carry smaller abrasion. For dusty Kahndaq pottery, the overall response should remain subdued, with restrained variation tied to handling and accumulated dust. These are proposed material interpretations, not claims about assets already inspected in Studio.

The failure case is a stone wall that glitters like plastic because tiny roughness changes dominate the light response. Another is a smooth-looking gold accent whose surface detail disappears because its roughness is uniformly extreme. For future validation, use a large moving light and a fixed camera, then repeat with a moving camera. Compare the material at close and gameplay distances and reduce texture quality to reveal unstable noise. Inspect the roughness map alone to see whether its major shapes correspond to plausible wear. Keep the lowest-frequency material identity intact before adding fine detail that may not survive normal viewing conditions.

Related: [Discipline index](INDEX.md) · [Texel allocation by visible information value](Texel%20allocation%20by%20visible%20information%20value.md) · [Keeping lighting out of the base-color map](Keeping%20lighting%20out%20of%20the%20base-color%20map.md) · [Dust over metal without turning everything metallic](Dust%20over%20metal%20without%20turning%20everything%20metallic.md)

## Sources and evidence scope

- [Roblox - PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance)
