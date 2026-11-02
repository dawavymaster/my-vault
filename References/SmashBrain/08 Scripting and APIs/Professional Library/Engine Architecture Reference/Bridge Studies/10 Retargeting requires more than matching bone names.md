---
title: "10 Retargeting requires more than matching bone names"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 10 Retargeting requires more than matching bone names

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's retargeting guide explains that matching bone names alone does not guarantee compatible animation because rest transforms, hierarchy, and scale also matter. It describes importer options that can remove tracks or normalize motion. Those options are native Godot behavior. SMASH's R6 workflow needs its own explicit joint mapping and cannot assume a general humanoid skeleton exists.

## Original SMASH exercise

Choose a reference animation with a strong readable punch and document the actual motion ingredients: weight shift, torso rotation, shoulder travel, hand path, support change, and recovery. Then map those intentions onto the available R6 segments. This is an adaptation task, not a promise that a full humanoid clip can be imported without redesign.

Record rest pose, local axes, hierarchy, scale, and the transform space expected by the target animation system. Create an isolated pose test for each mapped segment before transferring a whole sequence. A reversed local axis can make one pose look close while producing a wildly wrong arc through the transition. Test intermediate samples and the complete motion at normal speed.

Separate root movement from pose articulation. If a source clip moves its root while the gameplay controller also advances the actor, the apparent speed may double. If the source stride assumes different proportions, directly copying translations can cause support sliding. Decide which motion component is authoritative and which is represented through pose timing.

## Do not conceal mapping errors with smoothing

Twitchiness may come from wrong transform conventions, competing tracks, or discontinuous input data. Applying a generic smoothing filter can soften the symptom while preserving the wrong trajectory. Locate the first disagreement between source intent and target evaluation. Keep a small pose-and-motion fixture that demonstrates the corrected mapping before expanding to a long cutscene.

R6 has no native elbows or knees in the standard six-part body. Do not synthesize unsupported joints merely because the source reference bends them. Use deliberate whole-limb orientation, torso movement, contact staging, and camera composition to preserve the action's intent. Maintain approved BZ1 locomotion and unchanged flying characters; do not replace them as collateral damage from an ability retarget.

## Acceptance and Claude prompt

A pass includes a mapping table, rest-pose evidence, intermediate motion samples, and normal-speed review of support and hand paths. It states which source motion was adapted rather than reproduced literally. A successful import dialog is only file-processing evidence, not proof of correct motion.

“Analyze the reference action into movement intentions, then map them onto the actual R6 rig. Verify rest transforms, local axes, hierarchy, scale, and root-motion ownership with small pose fixtures. Show intermediate arcs and normal-speed footwork. Fix coordinate or ownership errors before adding smoothing, and preserve approved locomotion.”

Source: [Godot 4.7 reference](../Reference/tutorials/assets_pipeline/retargeting_3d_skeletons.md). Review scope: First 6500 source characters: bone rest, mappings, track removal, transform application, and motion scale.

Related: [Bridge index](INDEX.md) · [08 Blend graphs cannot repair unsupported poses](08%20Blend%20graphs%20cannot%20repair%20unsupported%20poses.md) · [09 Import recipes are part of the asset](09%20Import%20recipes%20are%20part%20of%20the%20asset.md) · [Library index](../INDEX.md).
