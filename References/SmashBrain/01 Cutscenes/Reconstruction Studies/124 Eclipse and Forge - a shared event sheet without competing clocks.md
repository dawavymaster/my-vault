---
title: 124 Eclipse and Forge - a shared event sheet without competing clocks
date: 2026-10-26
tags: [cutscenes, R6, Eclipse, Forge, workflow, testing]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 124 Eclipse and Forge - a shared event sheet without competing clocks

## Tool evidence boundary

The indexed creator post for [VFX Forge](https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553) describes particles, beams, trails, flipbooks, curved paths, lightning and property animation, along with editor utilities and a runtime emission module. It also mentions a Studio shared API. The direct forum page returned a JavaScript verification screen during this session; the indexed creator text was available. These are creator-described capabilities, not verified behavior in the user's installed version. No package was installed, no scripts were executed and no live effect was modified.

An indexed creator update for [ARC](https://devforum.roblox.com/t/arc-a-vfx-animation-plugin/4903133/8) mentions Forge conversion and synchronization features. Direct access likewise stopped at verification. This is a compatibility lead, not a tested migration path or a recommendation to replace the owner's Eclipse/Forge choices. Do not infer an API signature, exported schema or lossless conversion from a feature announcement.

Existing Eclipse/Blender version evidence is collected in [117 Eclipse handback - versioned evidence before animation approval](117%20Eclipse%20handback%20-%20versioned%20evidence%20before%20animation%20approval.md). Reuse that evidence with its tag-versus-documentation-label distinction; do not silently promote a repository heading into a claim about the installed plugin. The current owner workflow remains Eclipse for animation and camera, with Forge for effect authoring. Blender can support justified work without becoming an excuse to bypass the required rig and handoff checks.

## Original event-sheet design

Create one small event sheet before building a scene. Each row contains an event name, scene time in seconds, intended authoring frame, owner, payload description and cancellation behavior. Suggested semantic events include charge_start, launch, contact_accent, residue_release and control_return. Those names are proposed local conventions, not documented Forge commands. The event sheet should remain understandable even if the plugin export format changes.

Choose one runtime authority for scene progression. Other tracks consume that time or explicit events; they do not independently decide when the scene began. Animation, camera, cosmetic effects and gameplay authority have related but different responsibilities. A camera track can follow the scene. A cosmetic flash can respond to a contact event. The server's gameplay result must follow current game rules and validated state, not a visually guessed frame in a downloaded video.

For every event, state whether it is repeatable after seeking backward. Starting the same scene twice should not stack two copies of the camera controller or leave the first effect alive. Cancelling after charge but before release should not trigger a delayed projectile on the next animation. A late-loaded actor should have a defined fallback. These cases belong in the design before detailed polish, because a perfect first preview can hide broken lifecycle behavior.

Use a deliberately simple test before a complex cutscene: one rigid-R6 arm gesture, one camera move, one effect pulse and one cleanup event. Establish scale, root orientation, timeline rate and coordinate-space agreement. Compare the authoring preview with the actual requested runtime playback. If they differ, identify the transform or clock responsible. Do not compensate for a doubled root rotation by manually offsetting every effect layer.

## Quality handoff from animation to VFX

The animation deliverable must explain the body action without its effect. Supply an Eclipse preview with the main poses and support states visible. Record authored FPS, exported duration, intended root motion and the contact interval. The effect deliverable then names which pose or action each layer reinforces. A layer with no such purpose is a candidate for removal or redesign, not automatically an improvement.

Exaggeration is not permission to shake every transform. Choose where the strongest contrast belongs: a held preparation followed by a rapid sweep, a compact silhouette followed by a long extension, or a small charge followed by a large release. The effect should amplify that decision. If the camera, root, torso, weapon and noise layer all change direction independently, the result can read as twitching rather than energy.

Use a review packet with three synchronized views: clean animation, animation plus primary effect shape, and final composite. Include a fixed witness view when contact or footwork is under review. Mark any cinematic cheat that depends on the final camera. Test the same scene with effects reduced and with cancellation at several meaningful events. Current movement, UI, appearance and combat rules remain the controlling constraints.

## Compact Claude instruction

“Read current owner rules, retrieve study124 and the relevant character/version note, then use one semantic event sheet for Eclipse and Forge. Inspect the installed tools before choosing actual commands; never invent an API from a marketing feature. Prove the rigid-R6 body action and camera route first. Add nonmesh effect layers with explicit ownership and lifecycle. Test restart, cancellation and cleanup in the requested isolated implementation. Return evidence for animation, effects and runtime separately, with untested integration claims clearly labeled.”

This workflow is a retrieval and evaluation aid. It does not train model weights, guarantee professional quality or certify an untested plugin integration. Its value is making mistakes visible early enough to fix them.
