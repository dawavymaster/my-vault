---
title: Weapon rigs and constrained animation review
tags: [prompt, animation, blender, ik, quality]
date: 2026-10-15
---

# Weapon rigs and constrained animation review

Related: [Research index](../INDEX.md) · [Maul study](../Studies/Maul%20performance%20and%20weapon%20contact.md) · [Animation diagnosis](Animation%20diagnosis%20and%20contact%20polish.md)

This is a reusable future implementation prompt. Saving or reading it does not authorize changes to the live game. Apply it only when the owner explicitly asks to implement an animation change. During research-only work, produce a diagnosis or test specification instead.

## Copyable prompt

Improve the specifically authorized animation interaction by diagnosing its current rig, contact relationships and gameplay behavior before creating new animation. Use the current SmashBrain index, rules and owner preferences as context, then read only the relevant character and system notes. Compare historical notes with the actual current implementation. Preserve approved locomotion and UI. Only G may stun or knock down. Do not expand this task into a general movement overhaul.

Begin with a concrete defect. Name the clip, action phase, affected body part or prop, and the situation that exposes the problem. “The second hand separates from the hilt during the turn” is actionable. “It needs AAA animation” is a quality aspiration that must be translated into contact, spacing, timing and readability requirements. Capture the minimum evidence needed to reproduce the defect. Reuse that evidence until a change creates a new question.

Inspect the actual asset and rig before choosing a tool. Record whether the actor uses the relevant humanoid joints, a custom armature, separate rigid pieces or an existing authored animation system. Record the prop pivot and attachment ownership. Do not assume a Blender constraint exports directly into the game, and do not assume an engine IK feature is compatible with every custom rig. Use Blender for authored animation and necessary asset work when appropriate to the project pipeline. Keep the source editable and compare the exported result with it.

Map contact states over the action. For each hand, foot or prop, identify when it is free, reaching, attached, sliding, releasing or settling. A contact interval must specify its reference space: world, actor root, weapon, other character or moving platform. This makes it possible to distinguish a bad curve from a wrong coordinate-space assumption. Choose one authoritative owner for each relationship at a given time; do not let multiple independent scripts fight to position the same object.

For a two-handed weapon, verify the main grip first. The support hand should respond to the weapon's evaluated pose without forcing the shoulder into an impossible range. If the support hand cannot reach, fix the pose, grip offset or weapon placement before increasing the solver's influence. Keep the elbow bend direction deliberate. During a one-handed release, show the hand leaving the surface and ensure any support constraint stops influencing the arm at the intended phase.

For a throw and catch, match the evaluated world transform at the transition between free flight and hand ownership. Inspect the frame before, the transition frame and the frame after. A smooth-looking hand animation does not prevent a weapon snap caused by a parent-space change. Preserve the intended incoming direction, then let the wrist and arm settle. Test a missed catch, interrupted action or removed actor if those states exist in the game. Do not leave a hidden duplicate prop active to mask a bad transfer.

For foot contacts, identify the supporting foot and the duration of support. The body can continue moving while the foot remains planted if the joints and pelvis describe that transfer coherently. Do not pin both feet indiscriminately. Preserve momentum through turns, stops and landings while keeping the current control response. If the requested action uses an existing locomotion system, adapt the isolated action to that system rather than rebuilding locomotion without authorization.

Use the animation fundamentals as diagnostic questions. Anticipation should explain the coming action without adding unwanted input delay. Staging should make contact visible. Timing and spacing should distinguish preparation, acceleration, contact and recovery. Arcs should organize the body and weapon path. Follow-through and overlapping action should let secondary parts settle without drifting the main contact. Slow-in and slow-out should be chosen for the action rather than applied to every curve. Squash and stretch should preserve the character's intended volume and style. Exaggeration should clarify force, not break identity. Secondary action should support the focal event. Appeal should come from a clear silhouette and purposeful pose. Solid drawing, translated to 3D, should mean convincing balance, volume and perspective. Straight-ahead and pose-to-pose methods can be combined: establish essential contact poses, then explore the transitions within those constraints.

Before adding new keys, determine whether existing blending, retargeting, attachment offsets or limited IK can solve the defect. Use the smallest mechanism that reliably addresses the cause. Do not invoke Motion Matching, Motion Warping or Control Rig as generic magic words; verify that the actual project and tools support the intended feature. If they do not, describe the underlying need in plain terms and use the available pipeline. Tool names are not evidence of quality.

When using constraints in Blender, inspect influence, inverse offsets and evaluated transforms. Preserve a source copy before baking or clearing constraints. Bake only the intended object or bone scope and export range. Compare the bake against the original at contact and transition frames, then in continuous playback. If curve simplification changes a planted contact, reduce simplification or retain the necessary keys. Do not assume fewer keys always mean a better or faster runtime asset.

Review the intended camera and one diagnostic camera. The intended view proves the action reads; the diagnostic view reveals collisions or sliding hidden by perspective. Check the whole weapon, including the far tip, throughout its movement. Inspect the cape or accessories only where they can collide or damage the silhouette. Add effects after the motion reads without them. Use short accents to support a contact rather than persistent glare to hide it.

Batch related fixes. For a weapon issue, address grip, support hand, throw, catch and recovery together if they share the same cause. Then test that batch once through the real runtime. Do not repeatedly scan unchanged files, generate screenshots without a question, or narrate every minor edit. Keep a concise change record so the owner can understand what changed and revert the specific intervention if necessary.

Validate actual gameplay. Test a successful action, a miss, cancellation, interruption, camera transition and return to approved locomotion. Include representative actor sizes and network conditions when those affect the interaction. Check that the visual animation does not imply a hit before the authoritative result or keep a target restrained after its permitted state ends. Preserve controls and momentum. Record what was tested, what passed, what remains uncertain and the environment used.

Deliver the smallest complete improvement with evidence. “Zero bugs” is not a factual result without an exhaustive definition and tests. Aim for zero known blocking defects within the tested scope. Report only FIXED, IMPROVED, TESTED, FOUND and NEXT, scaled to the task. Do not claim success based solely on an animation editor preview. If implementation was not authorized, report the proposed correction and its test plan without changing live assets.

## Technical source boundaries

The [Blender 4.4 Child Of manual](https://docs.blender.org/manual/en/4.4/animation/constraints/relationship/child_of.html) documents animated influence and inverse offsets for parent-like constraints. This source is versioned; verify the installed version before following UI details. The [Blender 4.5 NLA API](https://docs.blender.org/api/4.5/bpy.ops.nla.html) exposes bake options including visual keying, selection scope and clearing constraints. These references support the existence of the mechanisms, not an automatic export guarantee or a tested project configuration.

The [Roblox IK guide](https://create.roblox.com/docs/animation/inverse-kinematics) describes IKControl with Type, EndEffector, Target and ChainRoot, along with constraints and playtesting. Treat those as required configuration concepts; inspect the actual rig and joint relationships. The guide's example is not proof that every custom SMASH actor can use it unchanged. No Blender rig or Roblox IK setup was created or tested during this research session.
