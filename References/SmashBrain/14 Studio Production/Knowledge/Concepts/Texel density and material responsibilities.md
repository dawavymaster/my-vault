---
title: "Texel density and material responsibilities"
tags: [knowledge, concept, modeling]
date: 2026-10-15
status: production-synthesis
implementation: false
---

# Texel density and material responsibilities

Related: [Modeling and materials](../Topics/Modeling%20and%20materials.md) · [Knowledge home](../INDEX.md)

## Why do adjacent objects look as if they belong to different games?

Texture consistency is a relationship between surface size, UV allocation and intended viewing distance. A huge image can still look blurry on a wall if that wall receives little UV space. A small nearby trim piece can look unnaturally crisp if its density is much higher. Compare related surfaces in the same camera view before choosing a resolution.

Keep color, roughness and relief responsibilities distinct. A painted bright highlight can fight the actual scene lighting. A roughness map communicates surface response; a normal map communicates small orientation changes. Figma is useful for graphic motifs, signage and layout, but does not automatically author physically meaningful material channels.

Reusable trims work best when they provide neutral construction detail. Unique damage repeated on every bay exposes the modular pattern. Reserve asymmetric wear for selected places, check mirrored lettering, and provide padding so distant sampling does not bleed unrelated atlas regions into one another. Compare near and reduced-size views.

**Review experiment:** place a wall, frame and prop together with a temporary scale/checker reference, then review their final materials in bright and dim conditions. Record any intentional density difference and its reason. Inspect current Roblox texture specifications and the actual import path before committing to formats or channel assumptions. The goal is a coherent image, not a universal maximum-resolution rule.

## Read together

- [Silhouette detail and viewing distance](Silhouette%20detail%20and%20viewing%20distance.md)
- [Modular kits and playable clearances](Modular%20kits%20and%20playable%20clearances.md)
- [Export contracts and round trip checks](Export%20contracts%20and%20round%20trip%20checks.md)
- [Choosing sprites beams trails or meshes](Choosing%20sprites%20beams%20trails%20or%20meshes.md)

## Basis and scope

Original production synthesis of existing vault research; no new footage viewing or runtime testing is claimed in this note. Use the linked study for its exact evidence scope.

- [VE06 Modular kits UV density and material consistency](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/VE06%20Modular%20kits%20UV%20density%20and%20material%20consistency.md)
- [VE01 Sprite and flipbook authoring for nonmesh effects](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/VE01%20Sprite%20and%20flipbook%20authoring%20for%20nonmesh%20effects.md)

<!-- knowledge:reference-evidence -->
## Reference connections

Existing reference studies addressing this specific question. Read each card for its source and review scope.

- [R001 Frontlines — grounded camera and material hierarchy](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R001%20Frontlines%20%20grounded%20camera%20and%20material%20hierarchy.md)
- [R021 Dress To Impress Halloween — cinematic faces, motivated light, and material contrast](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R021%20Dress%20To%20Impress%20Halloween%20%20cinematic%20faces,%20motivated%20light,%20and%20material%20contrast.md)
- [R022 Dandys World Found in the Woods — material storytelling and compact expression](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R022%20Dandys%20World%20Found%20in%20the%20Woods%20material%20storytelling%20and%20compact%20expression.md)
- [R048 Charge making of and surface hierarchy](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R048%20Charge%20making%20of%20and%20surface%20hierarchy.md)
- [R074 Tesla sphere material contrast](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R074%20Tesla%20sphere%20material%20contrast.md)
- [R078 Crate shop comparison](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R078%20Crate%20shop%20comparison.md)
<!-- /knowledge:reference-evidence -->
