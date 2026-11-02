---
title: NumberPose — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NumberPose.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NumberPose.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NumberPose

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NumberPose.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Holds the value applied to a specific FACS control.


A **NumberPose** holds the value applied to a specific FACS control. The
control which is affected depends on its name.

**NumberPose** instances are the building blocks of facial animation and, with
[Keyframes](Keyframe.md), make up
[KeyframeSequences](KeyframeSequence.md).

#### NumberPoses and Facial Animation

Although a **NumberPose** is assigned to a single FACS control by name, that
control can in turn affect multiple bones of the face rig. FACS controls act
as an abstraction layer between facial muscle movements and how they are
defined in the rig.

#### NumberPose Hierarchy

Contrary to [Pose](Pose.md) Instances, **NumberPose** instances cannot be
parented together. However, they all must be stored in a [Folder](Folder.md) named
**FaceControls** that is a child of the **Head** [Pose](Pose.md).

#### NumberPose Value

The Roblox animation system applies **NumberPose** values to the corresponding
FACS controls. Because those controls only respond to values between 0 and 1,
the values calculated by the animation system are always clamped to that
range.


**Inherits:** [PoseBase](PoseBase.md)

**Memory Category:** Animation

## Properties

### NumberPose.Value

The value that will be applied to the FACS control corresponding to the
[NumberPose](NumberPose.md).


The value that will be applied to the FACS control corresponding with the
[NumberPose](NumberPose.md).


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#numberpose) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
