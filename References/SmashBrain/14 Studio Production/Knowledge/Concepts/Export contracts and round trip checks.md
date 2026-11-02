---
title: "Export contracts and round trip checks"
tags: [knowledge, concept, pipeline]
date: 2026-10-15
status: production-synthesis
implementation: false
---

# Export contracts and round trip checks

Related: [Production pipeline and constraints](../Topics/Production%20pipeline%20and%20constraints.md) · [Knowledge home](../INDEX.md)

## Which source assumptions survive into the game?

Write the import contract before finishing the source asset. Record units, forward and up axes, origin or pivot convention, hierarchy, naming and material responsibilities. For animation, include rig identity, clip timing and how constraints become exportable motion. A visually correct Blender scene does not prove that the target will interpret these choices the same way.

Use a small representative test containing an opening, an asymmetric shape and a known grip or attachment. Symmetry can hide a mirrored axis. A centered cube can hide a pivot error. The test should expose the actual assumptions the final asset depends on before a large scene makes failures expensive to diagnose.

For weapons, compare imported grip relationships and tip paths against the source. For modular environments, compare scale, connection planes and collision openings. For materials, inspect channel alignment and lighting response. Keep editable originals and a record of the export settings so a correction can be repeated rather than recreated by memory.

**Review experiment:** capture the same diagnostic views in source and target, with dimensions and transforms recorded where relevant. Separate import success from runtime acceptance. A file that opens is only the first gate; contact, collision, timing and performance remain to be checked. This note proposes a process and does not claim a new SMASH asset was exported or installed.

## Read together

- [Hand and weapon ownership](Hand%20and%20weapon%20ownership.md)
- [Modular kits and playable clearances](Modular%20kits%20and%20playable%20clearances.md)
- [Texel density and material responsibilities](Texel%20density%20and%20material%20responsibilities.md)
- [Project constraints and evidence freshness](Project%20constraints%20and%20evidence%20freshness.md)

## Basis and scope

Original production synthesis of existing vault research; no new footage viewing or runtime testing is claimed in this note. Use the linked study for its exact evidence scope.

- [VE06 Modular kits UV density and material consistency](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/VE06%20Modular%20kits%20UV%20density%20and%20material%20consistency.md)
- [Weapon mass and the twelve principles](../../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Weapon%20mass%20and%20the%20twelve%20principles.md)
- [AN02 Whole-body contact and momentum laboratory](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/AN02%20Whole-body%20contact%20and%20momentum%20laboratory.md)

<!-- knowledge:reference-evidence -->
## Reference connections

Existing reference studies addressing this specific question. Read each card for its source and review scope.

- [R031 Nisky Roblox animation bridge](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R031%20Nisky%20Roblox%20animation%20bridge.md)
- [R032 Joey Carlino foot contact study](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R032%20Joey%20Carlino%20foot%20contact%20study.md)
- [R038 CGDive rig export contracts](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R038%20CGDive%20rig%20export%20contracts.md)
- [R048 Charge making of and surface hierarchy](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R048%20Charge%20making%20of%20and%20surface%20hierarchy.md)
- [R049 Sprite Fright process comparisons](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R049%20Sprite%20Fright%20process%20comparisons.md)
- [R075 VTF effect construction and review](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R075%20VTF%20effect%20construction%20and%20review.md)

Comparative production analysis:

- [Foot contact versus whole body coordination](../Comparisons/Foot%20contact%20versus%20whole%20body%20coordination.md) — When is a sliding-looking step a contact defect and when is it a coordination defect?
<!-- /knowledge:reference-evidence -->
