---
title: "Hand and weapon ownership"
tags: [knowledge, concept, animation]
date: 2026-10-15
status: production-synthesis
implementation: false
---

# Hand and weapon ownership

Related: [Animation and body mechanics](../Topics/Animation%20and%20body%20mechanics.md) · [Knowledge home](../INDEX.md)

## Which object drives the weapon at every beat?

A weapon needs one intelligible motion owner at a time. During a one-hand swing, the primary grip can drive the prop while the rest of the body follows its path. During a two-hand hold, the supporting hand must meet the second grip as the torso turns. Two visually fixed hands attached to incompatible paths create stretching or intersection that smooth curves cannot repair.

Write a short ownership sequence: held, second hand joins, support hand releases, thrown, caught, holstered. Mark each transition before adding finger detail. A release should be visible, and the outgoing prop should continue coherently from its preceding direction. A catch should establish the receiving hand before the prop suddenly follows it.

Long weapons amplify small angular errors. Track the tip or hammer head as well as the wrists. Check the route between key poses for floor and body penetration. If the prop supports the character, establish that contact first and pose the body around it; do not move the camera to conceal sliding.

**Review experiment:** capture the weapon alone, the skeleton with grips marked, and the final gameplay view. Verify each ownership transition after export. Record whether a constraint was baked, reproduced at runtime or intentionally replaced. The visual attachment and gameplay hit detection are different systems and must not silently redefine each other.

## Read together

- [Support contacts and root motion](Support%20contacts%20and%20root%20motion.md)
- [Weapon arcs and motion spacing](Weapon%20arcs%20and%20motion%20spacing.md)
- [Export contracts and round trip checks](Export%20contracts%20and%20round%20trip%20checks.md)
- [Confirmed outcomes and visual feedback](Confirmed%20outcomes%20and%20visual%20feedback.md)

## Basis and scope

Original production synthesis of existing vault research; no new footage viewing or runtime testing is claimed in this note. Use the linked study for its exact evidence scope.

- [AN02 Whole-body contact and momentum laboratory](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/AN02%20Whole-body%20contact%20and%20momentum%20laboratory.md)
- [Weapon mass and the twelve principles](../../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Weapon%20mass%20and%20the%20twelve%20principles.md)

<!-- knowledge:reference-evidence -->
## Reference connections

Existing reference studies addressing this specific question. Read each card for its source and review scope.

- [R004 Arsenal — expressive block rigs and readable weapon staging](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R004%20Arsenal%20%20expressive%20block%20rigs%20and%20readable%20weapon%20staging.md)
- [R023 Criminality Brawl — grounded urban atmosphere and weapon presentation](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R023%20Criminality%20Brawl%20%20grounded%20urban%20atmosphere%20and%20weapon%20presentation.md)
- [R029 Batman super and mechanical choreography](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R029%20Batman%20super%20and%20mechanical%20choreography.md)
- [R034 Pierrick motion paths and weapon arcs](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R034%20Pierrick%20motion%20paths%20and%20weapon%20arcs.md)
- [R038 CGDive rig export contracts](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R038%20CGDive%20rig%20export%20contracts.md)
- [R042 Sprite Fright facial acting and grip clarity](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R042%20Sprite%20Fright%20facial%20acting%20and%20grip%20clarity.md)
- [R043 Charge mechanical contact and restrained acting](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R043%20Charge%20mechanical%20contact%20and%20restrained%20acting.md)
- [R044 Wing It graphic appeal and prop acting](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R044%20Wing%20It%20graphic%20appeal%20and%20prop%20acting.md)
- [R050 Snow acting workflow and hand contact](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/References/R050%20Snow%20acting%20workflow%20and%20hand%20contact.md)

Comparative production analysis:

- [Small prop contact and large mechanical action](../Comparisons/Small%20prop%20contact%20and%20large%20mechanical%20action.md) — Can a quiet object interaction teach the same clarity needed for a spectacular vehicle sequence?
<!-- /knowledge:reference-evidence -->
