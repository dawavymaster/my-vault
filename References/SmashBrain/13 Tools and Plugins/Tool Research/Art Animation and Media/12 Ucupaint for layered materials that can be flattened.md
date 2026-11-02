---
title: "Ucupaint for layered materials that can be flattened"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Ucupaint for layered materials that can be flattened

Related: [Art animation and media index](INDEX.md) · [Asset Browser as a reviewed internal library](02%20Asset%20Browser%20as%20a%20reviewed%20internal%20library.md) · [TexTools for texel-density and bake diagnostics](11%20TexTools%20for%20texel-density%20and%20bake%20diagnostics.md) · [Krita for authored flipbooks and image automation](15%20Krita%20for%20authored%20flipbooks%20and%20image%20automation.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender addon or extension |
| Version | Creator release 3.0.0 published 2026-10-23 |
| Blender 4.4.3 | Creator says tested 2.76–5.3; includes4.4.3 declaratively, local witness unrun |
| License | GPL 3 repository metadata |
| Cost | Free base addon; sponsor features separate |
| Maintenance | Recent major release changes bake targets and interface |
| Recommendation | Shortlist material trial |

Ucupaint manages layered textures inside Blender. The latest creator release inspected is 3.0.0, which introduces a revised bake-target system and claims compatibility spanning the installed Blender version. This is more current than search results still describing2.4.9. A major release is also a reason to preserve old files before testing conversion.

The proposed benefit is keeping physical-material decisions editable without immediately adding a separate paid painting application. Use layers for a deliberate hierarchy: base substrate, manufacturing variation, contact wear and a few storytelling marks. Avoid covering every surface with noise. A clean hero silhouette and readable material separation should survive when all tiny scratches are hidden.

Adoption plan: inspect the existing environment first, then test the official release or Blender Extensions package in a disposable file if installation is later selected. Keep the layered source and a separate flattened export set. Name the intended channels explicitly; do not assume a packed ORM output is directly interchangeable with the destination's requested textures. Figma remains appropriate for flat signage and interface art.

Acceptance experiment: texture a simple curved metal prop with one painted region and one exposed edge. Export flattened color, normal and roughness witnesses at the intended resolution. Reconstruct a plain material without the addon and compare at matching lighting and exposure. Check seams, alpha boundaries, normal direction and how wear reads at gameplay distance. Pass if the flattened result preserves the intended hierarchy and requires no hidden Ucupaint dependency.

For non-mesh VFX, use an image-authoring workflow for controlled masks rather than turning every effect into displacement geometry. For physical props, use true geometric changes only where silhouette or contact needs them. The addon can reduce repetitive layer work, but it cannot decide whether a scratch pattern suits a character. No Ucupaint package, sponsor feature or sample file was downloaded or tested here.

## Primary evidence

- [Ucupaint creator release3.0.0](https://github.com/ucupumar/ucupaint/releases/tag/3.0.0)
- [Ucupaint repository](https://github.com/ucupumar/ucupaint)
