---
title: "Silhouette detail and viewing distance"
tags: [knowledge, concept, modeling]
date: 2026-10-15
status: production-synthesis
implementation: false
---

# Silhouette detail and viewing distance

Related: [Modeling and materials](../Topics/Modeling%20and%20materials.md) · [Knowledge home](../INDEX.md)

## Which model details survive the camera that players actually use?

Begin with the shape that identifies the object at its intended distance. A hero prop, distant rooftop and cinematic hand require different allocations of detail. If a weapon's profile is unclear in gameplay, more surface scratches will not solve it. If a close camera exposes a rough edge, a distant silhouette test alone is insufficient.

Compare large forms, medium construction and fine surface treatment separately. Large forms establish proportion and identity. Medium forms explain assembly and landmarks. Fine treatment supports material and age. Spend effort where each layer changes the image, and preserve readable negative spaces around grips, joints and openings.

Use geometry for visible profile and important depth, and consider material treatment for shallow details that do not need a silhouette. The choice depends on distance, lighting and the current target pipeline. A decorative bevel should not automatically become a complex collision edge. Conversely, a doorway that looks open must remain traversable with the actual character and camera.

**Review experiment:** capture thumbnail, gameplay and close cinematic views against representative backgrounds. Identify the first distance at which each detail changes perception. Keep simplified versions comparable in proportion and identity. Inspect exported normals and shading under more than one lighting setup before blaming texture resolution. This is a production review procedure, not a new triangle budget for every asset.

## Read together

- [Texel density and material responsibilities](Texel%20density%20and%20material%20responsibilities.md)
- [Modular kits and playable clearances](Modular%20kits%20and%20playable%20clearances.md)
- [Arena landmarks routes and visual noise](Arena%20landmarks%20routes%20and%20visual%20noise.md)
- [Performance budgets from repeatable scenes](Performance%20budgets%20from%20repeatable%20scenes.md)

## Basis and scope

Original production synthesis of existing vault research; no new footage viewing or runtime testing is claimed in this note. Use the linked study for its exact evidence scope.

- [VE06 Modular kits UV density and material consistency](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/VE06%20Modular%20kits%20UV%20density%20and%20material%20consistency.md)
- [VE10 Arena runtime budgets collision destruction and VFX readability](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/VE10%20Arena%20runtime%20budgets%20collision%20destruction%20and%20VFX%20readability.md)
- [Weapon mass and the twelve principles](../../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Weapon%20mass%20and%20the%20twelve%20principles.md)

<!-- knowledge:reference-evidence -->
## Reference connections

Existing reference studies addressing this specific question. Read each card for its source and review scope.

- [R006 Blackhawk Rescue Mission 5 — formation, weather, and vehicle mass](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R006%20Blackhawk%20Rescue%20Mission%205%20formation,%20weather,%20and%20vehicle%20mass.md)
- [R008 Tower Defense X — ensemble silhouettes and battlefield hierarchy](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R008%20Tower%20Defense%20X%20ensemble%20silhouettes%20and%20battlefield%20hierarchy.md)
- [R013 Creatures of Sonaria — biome identity and nonhuman silhouette design](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R013%20Creatures%20of%20Sonaria%20%20biome%20identity%20and%20nonhuman%20silhouette%20design.md)
- [R016 Dungeon Quest Yokai Peak — combat scale and equipment readability](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R016%20Dungeon%20Quest%20Yokai%20Peak%20%20combat%20scale%20and%20equipment%20readability.md)
- [R046 Hero drawn poses and dimensional staging](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R046%20Hero%20drawn%20poses%20and%20dimensional%20staging.md)
- [R055 Stylized smoke breakup](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R055%20Stylized%20smoke%20breakup.md)
- [R062 Thunder dragon anatomy and energy](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R062%20Thunder%20dragon%20anatomy%20and%20energy.md)
- [R068 Earth spikes material and contact](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R068%20Earth%20spikes%20material%20and%20contact.md)
- [R074 Tesla sphere material contrast](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R074%20Tesla%20sphere%20material%20contrast.md)

Comparative production analysis:

- [Smoke mass versus smoke breakup](../Comparisons/Smoke%20mass%20versus%20smoke%20breakup.md) — When should a cloud feel solid and when should it become perforated?
<!-- /knowledge:reference-evidence -->
