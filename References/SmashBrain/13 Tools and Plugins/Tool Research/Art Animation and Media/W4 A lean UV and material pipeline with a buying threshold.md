---
title: "A lean UV and material pipeline with a buying threshold"
tags: [tool-research, production-workflow, proposed-experiment]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# A lean UV and material pipeline with a buying threshold

Related: [Art animation and media index](INDEX.md) · [glTF exporter with a destination contract](05%20glTF%20exporter%20with%20a%20destination%20contract.md) · [UVPackmaster for measurable packing constraints](10%20UVPackmaster%20for%20measurable%20packing%20constraints.md) · [TexTools for texel-density and bake diagnostics](11%20TexTools%20for%20texel-density%20and%20bake%20diagnostics.md) · [Ucupaint for layered materials that can be flattened](12%20Ucupaint%20for%20layered%20materials%20that%20can%20be%20flattened.md) · [Krita for authored flipbooks and image automation](15%20Krita%20for%20authored%20flipbooks%20and%20image%20automation.md) · [Material Maker for reproducible procedural textures](16%20Material%20Maker%20for%20reproducible%20procedural%20textures.md) · [Substance Painter when complex material work justifies cost](17%20Substance%20Painter%20when%20complex%20material%20work%20justifies%20cost.md)

## Establish the baseline before adding tools

A useful tool evaluation starts with an actual defect and a baseline cost. Examples are repeated seam bleed, inconsistent texture scale across a kit, slow mask revisions or unreliable export naming. Do not compare applications by counting features. Compare how reliably each one solves the same representative production task.

Choose a small physical asset that includes a curved surface, a hard edge, a unique emblem and a repeated material region. Lock its silhouette and intended camera distance. Define texture resolution, required channels and a destination material contract. Record which surfaces may mirror and which need unique painting. These decisions make UV packing and painting trials comparable.

## Divide responsibilities

Blender remains the model and UV source. Existing packing tools provide the baseline. TexTools may help diagnostics and density consistency; UVPackmaster may help constrained packing; Ucupaint may keep layered material work in Blender. Krita is suited to authored image work, Material Maker to procedural maps, and Painter to complex material workflows when its cost and learning overhead are justified.

This is a menu of alternatives, not a requirement to install seven applications. Select the smallest combination that passes the asset witness. Figma still owns appropriate flat graphic work such as signage, labels and interface elements. Avoid round-tripping an asset through multiple painting applications simply to imitate a large studio's software list.

## Measure the UV decision

Record texel-density variation, wasted area, padding at delivery resolution and time to make a revision. A denser packing result is not better if a visible seam bleeds or an important emblem loses detail. Downsample the texture and inspect likely mip behavior visually. Keep intentional density exceptions documented so an automation does not normalize away a justified hero region.

Review the unwrap before packing. Distortion, wrong seam placement and poorly separated material regions are not packing failures. Make one change at a time and keep a copy of the previous accepted layout. If the tool cannot preserve required orientations or unique regions, reject the proposed preset rather than silently altering the design.

## Material and export witness

Build broad substrate and roughness relationships first. Add contact wear and narrative detail only where the object supports them. Test in neutral lighting and a representative game environment. The same texture can appear different under different exposure and tone mapping, so keep those conditions in the comparison record.

Flatten the material into the required output maps and reconstruct it without the authoring addon. Inspect seams, normal direction, alpha, channel interpretation and dependencies. Then perform a later destination import. A material that looks excellent in a proprietary preview but loses its identity after flattening has not passed. Keep the editable master separate from the delivered maps so corrections remain cheap.

## Commercial decision rule

For a paid candidate, record the exact edition, license terms, checkout cost and support route at the time of a real purchase decision. This research deliberately leaves unverified prices unknown. Run the same witness with the existing stack and the candidate. Compare total completion time, revision time, failure rate and final quality, including the cost of learning and maintaining another tool.

A paid tool earns adoption when it solves a recurring measured bottleneck and produces a maintainable handoff. A free tool also has costs in setup, troubleshooting and context switching. Claude should recommend one route with a reason and retain a fallback. It should not present a large plugin list as evidence of expertise or request installations before a concrete evaluation task exists.
