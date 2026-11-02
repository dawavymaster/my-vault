---
title: "Blender tool candidate - prove transfer before adding complexity"
date: 2026-10-26
tags: [blender, eclipse, tools, validation]
evidence: primary-text-reviewed-and-untested-workflow
session: 036
---

# Blender tool candidate - prove transfer before adding complexity

## Verified reading and untested claims

The [Staticaliza Blender Animation Tools repository](https://github.com/Staticaliza/Staticaliza-Blender-Animation-Tools) describes Roblox rig import/export, posing and camera utilities, onion skins, dynamic parenting and impact-frame export. Its README claims Blender 4.2–5.2 support and identifies a GPL-3.0-or-later license. It also describes an installation path that enables online access and recommends Studio companions. These are repository claims read on 2026-10-26; no release was installed, no companion plugin was added and no source code was executed. A supported-version statement is not proof of compatibility with this project's current rig or Eclipse workflow.

Roblox's [Blender guide](https://create.roblox.com/docs/art/blender) explicitly discusses preserving position, orientation and scale between Blender and Studio. It distinguishes Blender's Z-up convention from Studio's Y-up convention and gives import/export setup guidance. That is a reason to calibrate the actual transfer path. It does not mean every third-party exporter should be forced through the same axis conversion a second time.

## A capability matrix before adoption

Keep Eclipse as the primary animation and camera authoring tool under current owner preferences. A Blender addition must solve a named problem: for example, inspecting pose arcs, authoring a difficult camera relation or managing a prop attachment. For each proposed capability, record the input, expected output, version, necessary permissions, failure mode and fallback. “More tools” is not a measurable benefit if the workflow loses timing or adds an unverified conversion step.

Use the following original acceptance fixture in an isolated, authorized test context. Create one rigid R6 test actor, one asymmetrical physical prop and one camera. Use an easily recognized neutral pose, a left-arm-only pose, a torso rotation and a known root translation. Put two visual markers at known separations. The asymmetry detects mirrored transforms; the known distance detects scale drift; the single-arm pose detects joint mapping errors. Record expected transforms before any export.

Include a short attachment change if that is the capability under evaluation. The prop begins in a stable world location, attaches to the hand for a defined interval and releases into another known pose. The test passes only when the world transform remains continuous at both transitions and the hand-relative transform is stable while attached. A visually acceptable single screenshot cannot detect a one-frame jump or an unnoticed pivot switch.

## Time and camera calibration

Declare frame rate, start time and duration. Choose a motion with one unmistakable peak and compare its time after round trip. Check whether frame indexing is inclusive or exclusive at the end and whether a resampler changes held keys. A one-frame error at a contact may be visible even when a long take's total duration appears correct. Record the actual sample times, not merely the application's displayed frame number.

For camera transfer, compare the same marker arrangement from the same world position and orientation. Check framing and perspective as separate questions. A matching transform with a mismatched field of view can still produce a different image. If a source records lens units rather than field of view, document the conversion assumptions. Never repair an unexplained camera mismatch by moving the actors until one frame looks similar; that corrupts the motion calibration.

## Keep rigid R6 constraints explicit

A general rig tool may offer IK, deforming chains or simulated ragdolls. Availability does not authorize their use in the final SMASH rig. Ensure the output retains the six rigid visible body parts and expected joints, with no elbow/knee deformation or changing limb scale. Use a temporary helper control only if its result can be baked into the approved representation and verified. Record the distinction between a control rig and the delivered animation.

Retain approved locomotion and catalog hair. Do not import a convenient reference rig over the actual player setup. Do not treat hair, facial assets or a creator's model as licensed merely because a tool is open source. Tool license, content license and account permissions are separate records.

## Decision rule

Adopt a candidate only after its specific fixture passes and the resulting workflow reduces a measured problem: fewer manual correction steps, lower contact error, more reliable camera matching or easier review. Keep a known-good export and a rollback path. If online setup, source review or installation approval is missing, leave the candidate as researched but untested. This session provides that intake plan and primary-source pointers. It makes no claim of a successful install, improved Blender performance or a working Eclipse round trip.

## Related work

[162 Race to the Truth - slopes crowds and contrast in action](162%20Race%20to%20the%20Truth%20-%20slopes%20crowds%20and%20contrast%20in%20action.md) · [164 One scene four beats - a compact Claude directing assignment](164%20One%20scene%20four%20beats%20-%20a%20compact%20Claude%20directing%20assignment.md) · [159 R6 tumble translation - exaggeration without borrowed joints](159%20R6%20tumble%20translation%20-%20exaggeration%20without%20borrowed%20joints.md) · [160 ISLE duel - assign the attack the defense and the pause](160%20ISLE%20duel%20-%20assign%20the%20attack%20the%20defense%20and%20the%20pause.md)

[Session036 register](../Reference%20review%20register%20036.md) · [Current owner preferences](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
