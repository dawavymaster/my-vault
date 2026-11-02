---
title: "Non-mesh VFX authoring from silhouette to spatial behavior"
tags: [tool-research, production-workflow, proposed-experiment]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Non-mesh VFX authoring from silhouette to spatial behavior

Related: [Art animation and media index](INDEX.md) · [Krita for authored flipbooks and image automation](15%20Krita%20for%20authored%20flipbooks%20and%20image%20automation.md) · [Material Maker for reproducible procedural textures](16%20Material%20Maker%20for%20reproducible%20procedural%20textures.md) · [Ucupaint for layered materials that can be flattened](12%20Ucupaint%20for%20layered%20materials%20that%20can%20be%20flattened.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md) · [OBS native WebSocket for repeatable capture](20%20OBS%20native%20WebSocket%20for%20repeatable%20capture.md) · [FFmpeg and ffprobe as the media evidence layer](21%20FFmpeg%20and%20ffprobe%20as%20the%20media%20evidence%20layer.md) · [VFX Forge existing plugin and runtime export contract](23%20VFX%20Forge%20existing%20plugin%20and%20runtime%20export%20contract.md)

## Define the effect's job

For each effect, state what the player must understand: charge, direction, reach, contact, damage timing or recovery. Then choose a small visual vocabulary. A spatial effect can be non-mesh while still reading in depth through particle placement, beams, trails, attachment motion and carefully controlled layering. VFX Forge remains the primary effect-authoring route; this study does not claim a particular Forge command or unverified importer.

Separate physical props and sets from energy visuals. The current project permits physical meshes and the Green Lantern construct exception, but ordinary impact energy should not become a mesh simply because a modeling tool can generate it. The representation should follow the approved visual requirement and readability budget.

## Design a timed shape sequence

Create a written timing strip before making textures. Use phases such as gathering, compression, release, breakup and disappearance, with an explicit maximum screen footprint. Decide which phase is the focal point and which phases remain quiet. A strong effect often depends on contrast between phases, not on every frame being equally bright and busy.

Krita is a candidate for deliberate painted frame shapes; Material Maker is a candidate for controllable procedural masks. Choose one based on the image problem. Hand-painted silhouettes may be best for sharp expressive accents. A procedural graph may be better for a family of consistent breakup masks. Either route should preserve an editable master, an export manifest and a stable center of registration.

## Image acceptance before spatial assembly

Inspect exported frames on black, white and a representative background. Look for edge halos, accidental matte colors, clipped contours, inconsistent centers and final-frame residue. Play the sequence at the intended timing instead of judging only a contact sheet. If the atlas pipeline uses padding or channel packing, verify those conventions with a small witness before exporting a large library.

Do not let random texture variation become random effect timing. A deterministic seed and documented phase sequence make comparisons possible. Build one clear primary silhouette, then add secondary breakup only where it helps communicate material or motion. The highest-value review question is often whether removing a layer makes the action easier to read.

## Spatial acceptance in a later test scene

Assemble a small Forge witness using verified supported primitives. Inspect from front, side, above and the intended gameplay camera. Check whether the effect collapses to an obvious flat card at an important angle. If it does, adjust spatial placement and motion rather than automatically adding mesh volume. Ensure that attachments follow the correct actor or world frame and that trails do not jump during teleports or abrupt resets.

Test the effect with multiple simultaneous actors and both light and dark environments. Record peak visible layers, screen occupancy and lifetime. Compare visual clarity and frame time with the effect enabled and disabled under the same camera. These are proposed measurements, not results from this research. Do not invent universal particle budgets without the target device and scene context.

## Cutscene and gameplay variants

The cinematic version may have a carefully controlled camera and a larger focal effect. The gameplay version must preserve opponent silhouettes, attack direction and response windows. Keep shared art identity but permit different density, exposure and secondary layers. Never change damage or stun rules merely to accommodate a dramatic visual.

Claude should deliver a phase sheet, image review, spatial review and performance comparison as separate evidence. If only images were reviewed, label the effect untested in motion. If only one camera was checked, record the coverage gap. The goal is a designed motion phrase that survives context, not a folder of impressive textures.
