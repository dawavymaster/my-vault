---
title: "02 Rigid six-part export and reimport evidence"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 02 Rigid six-part export and reimport evidence

Related: [Lab index](INDEX.md) | [01 Root translation cannot repair every foot plant](01%20Root%20translation%20cannot%20repair%20every%20foot%20plant.md) | [04 Frame origins and motion sampling across tools](04%20Frame%20origins%20and%20motion%20sampling%20across%20tools.md) | [08 Numerical transfer success and visual rejection can coexist](08%20Numerical%20transfer%20success%20and%20visual%20rejection%20can%20coexist.md)

## What was actually tested

Blender 4.4.3 created six cuboid mesh parts, each with exactly one vertex group at weight one. Seven bones include the root, torso, head, two arms, and two legs. There are no elbow or knee chains. A nonidentity armature translation, rotation, and uniform scale exercise more than the trivial origin-aligned case. Five keyed poses give the torso, arms, root, and one leg distinct motion.

The fixture is explicitly a transfer test. It is not a polished punch, a production Roblox rig, or an approved animation reference. Its silhouette samples show merged limbs and weak separation in several views. This is useful evidence that a technically intact asset can still fail artistic review.

The experiment saved the source Blender scene, exported a selected armature and meshes to GLB with animation sampling enabled, reset to a fresh scene, and imported that GLB. Nine source times were compared against their corresponding imported times. The comparison uses the maximum of nearest-vertex distances in both directions for each evaluated mesh. This accommodates vertex duplication at export seams while still checking the displayed geometry.

The imported animation starts at frame zero while the source starts at frame one. The comparison therefore records a minus-one-frame offset. With that mapping, the largest measured geometric discrepancy was approximately 0.000001592 Blender world units. The acceptance limit for this controlled test was 0.0001 units. All twelve checks passed, including rigid part dimensions, conflicting contacts, invalid input, and the round-trip comparison.

## What this does not establish

Blender-to-GLB-to-Blender success does not establish Blender-to-Eclipse or Blender-to-Roblox success. It does not test Motor6D rest transforms, engine ownership, network behavior, animation priority, root motion conventions, marker events, attachment names, or the game's approved movement pack. It also does not test arbitrary constraints, drivers, multiple action slots, shape keys, or nonuniformly scaled production rigs.

A symmetric nearest-vertex metric is appropriate for this fixed cuboid fixture. It does not prove matching topology or vertex identity. A mesh with a different topology can occupy the same positions. Materials, normals, tangent orientation, UVs, weights after reimport, and collision geometry need their own checks when they matter to the handoff.

## Production adaptation

Duplicate the actual approved rig into a controlled exchange test. Record its hierarchy and rest transforms before animation. Use a short deliberately diagnostic action containing an isolated root displacement, a torso turn, an arm swing, a leg lift, and a return to rest. Make every event visually different so that a swapped axis or a missing track is immediately apparent.

Compare both key times and the intervals between them. A file can preserve five poses while changing interpolation. Carry frame rate, time origin, clip range, axis conversion, unit conversion, selected objects, and exporter settings in the report. Do not repair a mismatch by manually nudging the imported rig until it resembles the source; that hides the exchange error.

The next milestone is an actual Eclipse/Studio test on a disposable rig with versioned assets and a playback capture. Until that exists, the correct status is local Blender exchange verified, runtime exchange untested.
