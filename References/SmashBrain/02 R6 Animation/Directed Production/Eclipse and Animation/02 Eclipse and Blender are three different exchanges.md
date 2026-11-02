---
title: "Eclipse and Blender are three different exchanges"
tags: [research, eclipse, animation, r6, directed-production]
date: 2026-10-19
status: researched-guidance
---

# Eclipse and Blender are three different exchanges

Related: [Animation index](INDEX.md) · [Directed production](../../../90%20Research%20Archive/Campaigns/Directed%20Production%20Expansion%202026-10-19/INDEX.md) · [Existing plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Separate the operations

The current companion source offers an OBJ rig importer, an armature JSON exporter and a paired animation/camera synchronization workflow. These solve different problems. Importing a rig does not prove animation transfer. Exporting an armature description does not prove that the installed Eclipse build understands every serialized constraint. Sending samples does not prove the final game plays them correctly. [Creator companion source](https://github.com/riftkuro/eclipse-blender/tree/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41).

| Need | Relevant route | Evidence available here |
|---|---|---|
| Bring an Eclipse-exported rig into Blender | Companion Import Rig (.obj) | Source operator inspected; local UI operation unrun |
| Bring a Blender control armature into Eclipse | Export Armature (.json), then demonstrated Add Armature / Import JSON | Eight tutorial stills and captions inspected; no local import performed |
| Transfer animation and cameras between paired objects | Open Eclipse animation, companion connection, explicit pairing/direction, send animation | Source inspected and transform helpers tested; end-to-end transfer unrun |

The creator release v1.5.15 addresses armature-exported objects parented through Empties or curves. This is relevant to visors, eyes and hair that disappear from an imported control rig. Record the source version before diagnosing an incomplete hierarchy. Do not describe that release as proof that all accessory or deformation combinations work. [Release](https://github.com/riftkuro/eclipse-blender/releases/tag/v1.5.15).

## A practical decision procedure

First identify the source of truth. If Eclipse is the editable master and Blender is only supplying a prop, export the prop through the modeling pipeline and leave the animation in Eclipse. If a complex Blender action already exists, retain that action and test the bridge using a short representative section. If the intent is to animate with Blender-style controls inside Eclipse, use the armature route and test those controls there. These choices reduce accidental double authoring.

For a future paired transfer, open one explicit Eclipse file, identify one output armature, choose one camera and record the direction. The companion source's panel instructs the user to open a file in Eclipse and use Blender Import. The panel exposes Start Server and Send Animation to Eclipse. Those labels are source evidence, not a claim that the local add-on is installed or registered. No connection token was read and no server was started in this research pass.

Use a one-second calibration action before a long sequence. Place a marked point on the floor, turn the torso, raise one arm, move the root a known distance and change the camera to a known vertical FOV. Compare source and destination at 0, 0.5 and 1 second. Then test the project's most fragile feature: a planted foot, a parented prop, a multi-turn spin or a stepped accent. Save both sides before accepting the transfer.

## Mapping must be explicit when names collide

The isolated test created bones named Left Arm and Left_Arm. Both normalize to the same name, so automatic name matching correctly refused the ambiguous track. An explicit map resolved it; a stored track identifier also resolved it. This is a measured source-function result. Rename or map deliberately instead of repeatedly re-exporting and hoping a different bone is chosen. See the [test report](03%20Measured%20Blender%20bridge%20checks%20and%20limits.md).

Do not “fix” conversion by adding a global 90-degree rotation and an arbitrary scale until the existing conversion is understood. A rigid alignment can make one pose look right while pivots drift in motion. Measure at least two separated positions and one rotated pose. If the source and target differ in proportions, the problem is retargeting, not just coordinate axes.

## Stop conditions that save production time

If the short witness fails, keep the full sequence in its authoring application and repair the failing exchange stage. If a tool is unavailable, record the exact missing operation and preserve the prepared artifact. Do not invent a successful import or silently switch animation editors. Missing local validation does not invalidate the source research; it limits the production claim.
