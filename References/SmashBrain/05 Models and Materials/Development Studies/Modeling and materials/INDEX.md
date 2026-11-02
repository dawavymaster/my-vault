---
title: "Modeling and materials production research"
tags: [development, art, index]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Modeling and materials production research

Use these notes to diagnose the specific difference between an attractive source model and a reliable game asset. They cover geometry, shading, UVs, texture baking, material interpretation, pivots, collision and distance review without collecting raw asset packs.

These notes distinguish documented capabilities from original SMASH production proposals. They are research, not runtime tests or approval to modify the game. Approved locomotion and Theme089/Inked Steel UI remain protected; only G may stun or knock down. No new footage was viewed in this pass. Blender documentation versions are source versions, not a claim about the installed application.

## Production questions

- [Smooth shading cannot repair a faceted silhouette](Smooth%20shading%20cannot%20repair%20a%20faceted%20silhouette.md)
- [Separating reversed faces from broken custom normals](Separating%20reversed%20faces%20from%20broken%20custom%20normals.md)
- [Bevel width and weighted normals as separate choices](Bevel%20width%20and%20weighted%20normals%20as%20separate%20choices.md)
- [Triangulation as a controlled export decision](Triangulation%20as%20a%20controlled%20export%20decision.md)
- [UV seams chosen for material flow and visibility](UV%20seams%20chosen%20for%20material%20flow%20and%20visibility.md)
- [Texel allocation by visible information value](Texel%20allocation%20by%20visible%20information%20value.md)
- [UV padding that survives distant views](UV%20padding%20that%20survives%20distant%20views.md)
- [Mirrored UVs and asymmetric normal details](Mirrored%20UVs%20and%20asymmetric%20normal%20details.md)
- [Bake cages that avoid detail from neighboring surfaces](Bake%20cages%20that%20avoid%20detail%20from%20neighboring%20surfaces.md)
- [Keeping lighting out of the base-color map](Keeping%20lighting%20out%20of%20the%20base-color%20map.md)
- [Roughness variation at the scale of the material](Roughness%20variation%20at%20the%20scale%20of%20the%20material.md)
- [Dust over metal without turning everything metallic](Dust%20over%20metal%20without%20turning%20everything%20metallic.md)
- [Atlas grouping and material splits as a production tradeoff](Atlas%20grouping%20and%20material%20splits%20as%20a%20production%20tradeoff.md)
- [Pivots and true dimensions through the importer](Pivots%20and%20true%20dimensions%20through%20the%20importer.md)
- [Collision proxies that respect visible openings](Collision%20proxies%20that%20respect%20visible%20openings.md)
- [Distance simplification that protects the silhouette](Distance%20simplification%20that%20protects%20the%20silhouette.md)
- [Modular joins without shading or texture discontinuities](Modular%20joins%20without%20shading%20or%20texture%20discontinuities.md)
- [Asset acceptance when documentation and previews disagree](Asset%20acceptance%20when%20documentation%20and%20previews%20disagree.md)

Related: [Development home](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md) · [Existing concept foundation](../../../14%20Studio%20Production/Knowledge/Concepts/Texel%20density%20and%20material%20responsibilities.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

<!-- development:specialist -->
## Specialist and cross-discipline work

[Modeling and Materials Specialist](../../../14%20Studio%20Production/Agents/Modeling%20and%20Materials%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->

<!-- development:showcase-0 -->
## Inspected visual example

[Beyond the Dark - architectural depth and focal hierarchy](../../../90%20Research%20Archive/Campaigns/Development%20Showcase%20Studies%202026-10-15/Beyond%20the%20Dark%20-%20architectural%20depth%20and%20focal%20hierarchy.md) records visible evidence, transfer ideas and untested assumptions.
<!-- /development:showcase-0 -->

<!-- motion-atlas-topic-routes -->
## Related source and production routes

- [Modeling reference](../../Motion%20Atlas/Blender%20Production%20Reference/Routes/Modeling%20and%20Geometry%20Nodes.md)
- [Material reference](../../Motion%20Atlas/Blender%20Production%20Reference/Routes/Materials%20Shading%20and%20Textures.md)
<!-- /motion-atlas-topic-routes -->
