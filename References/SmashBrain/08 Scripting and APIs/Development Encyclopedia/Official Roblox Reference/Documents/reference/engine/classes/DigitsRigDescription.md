---
title: DigitsRigDescription — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DigitsRigDescription.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DigitsRigDescription.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DigitsRigDescription

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DigitsRigDescription.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Maps the 15 phalanx joints of one hand (5 fingers, 3 joints each) and exposes
forward- and inverse-kinematics helpers for controlling finger poses at
runtime.


Enables interoperability of animations across hand rigs and drives the hand
finger solver. Each `DigitsRigDescription` maps the 15 phalanx joints of one
hand (5 fingers with 3 joints each) to engine instances, stores their T-pose
adjustments, and exposes forward- and inverse-kinematics helpers for
controlling finger poses at runtime.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Animation

## Properties

### DigitsRigDescription.Index1

The instance mapped to the proximal (first) phalanx of the index finger.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) instance
mapped to the proximal (first) phalanx of the index finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Index1TposeAdjustment

CFrame applied to `Index1` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Index1` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Index2

The instance mapped to the medial (second) phalanx of the index finger.


The `Instance` mapped to the medial (second) phalanx of the index finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Index2TposeAdjustment

CFrame applied to `Index2` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Index2` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Index3

The instance mapped to the distal (third) phalanx of the index finger.


The `Instance` mapped to the distal (third) phalanx of the index finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Index3TposeAdjustment

CFrame applied to `Index3` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Index3` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.IndexRange

Motion range vector for the index finger used by the finger solver.


A `Vector3` describing the motion range of the index finger, used by the
finger solver.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.IndexSize

Size of the index finger used by the finger solver to preserve contacts.


Size of the index finger, used by the finger solver to preserve contacts.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Middle1

The instance mapped to the proximal (first) phalanx of the middle finger.


The `Instance` mapped to the proximal (first) phalanx of the middle
finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Middle1TposeAdjustment

CFrame applied to Middle1 to normalize the joint into its canonical T-pose
orientation before retargeting or solving.


`CoordinateFrame` applied to `Middle1` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Middle2

The instance mapped to the medial (second) phalanx of the middle finger.


The `Instance` mapped to the medial (second) phalanx of the middle finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Middle2TposeAdjustment

CFrame applied to `Middle2` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Middle2` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Middle3

The instance mapped to the distal (third) phalanx of the middle finger.


The `Instance` mapped to the distal (third) phalanx of the middle finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Middle3TposeAdjustment

CFrame applied to `Middle3` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Middle3` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.MiddleRange

Motion range vector for the middle finger used by the finger solver.


A `Vector3` describing the motion range of the middle finger, used by the
finger solver and scalable-property system.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.MiddleSize

Scale factor for the middle finger used by the scalable-property system.


Scale factor for the middle finger, used when the rig is scaled through
the scalable-property system.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Pinky1

The instance mapped to the proximal (first) phalanx of the pinky finger.


The `Instance` mapped to the proximal (first) phalanx of the pinky finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Pinky1TposeAdjustment

CFrame applied to `Pinky1` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Pinky1` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Pinky2

The instance mapped to the medial (second) phalanx of the pinky finger.


The `Instance` mapped to the medial (second) phalanx of the pinky finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Pinky2TposeAdjustment

CFrame applied to Pinky2 to normalize the joint into its canonical T-pose
orientation before retargeting or solving.


`CoordinateFrame` applied to `Pinky2` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Pinky3

The instance mapped to the distal (third) phalanx of the pinky finger.


The `Instance` mapped to the distal (third) phalanx of the pinky finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Pinky3TposeAdjustment

CFrame applied to `Pinky3` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Pinky3` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.PinkyRange

Motion range vector for the pinky finger used by the finger solver.


A `Vector3` describing the motion range of the pinky finger, used by the
finger solver and scalable-property system.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.PinkySize

Scale factor for the pinky finger used by the scalable-property system.


Scale factor for the pinky finger, used when the rig is scaled through the
scalable-property system.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Ring1

The instance mapped to the proximal (first) phalanx of the ring finger.


The `Instance` mapped to the proximal (first) phalanx of the ring finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Ring1TposeAdjustment

CFrame applied to `Ring1` to normalize the joint into its canonical T-pose
orientation before retargeting or solving.


`CoordinateFrame` applied to `Ring1` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Ring2

The instance mapped to the medial (second) phalanx of the ring finger.


The `Instance` mapped to the medial (second) phalanx of the ring finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Ring2TposeAdjustment

CFrame applied to `Ring2` to normalize the joint into its canonical T-pose
orientation before retargeting or solving.


`CoordinateFrame` applied to `Ring2` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Ring3

The instance mapped to the distal (third) phalanx of the ring finger.


The `Instance` mapped to the distal (third) phalanx of the ring finger.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Ring3TposeAdjustment

CFrame applied to `Ring3` to normalize the joint into its canonical T-pose
orientation before retargeting or solving.


`CoordinateFrame` applied to `Ring3` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.RingRange

Motion range vector for the ring finger used by the finger solver.


A `Vector3` describing the motion range of the ring finger, used by the
finger solver and scalable-property system.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.RingSize

Scale factor for the ring finger used by the scalable-property system.


Scale factor for the ring finger, used when the rig is scaled through the
scalable-property system.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Side

Which hand this description belongs to: `None`, `Left`, or `Right`.


Which hand this description belongs to: `None`, `Left`, or `Right`. Used
when mapping `HandRigLabel` joints to the corresponding `HumanoidRigLabel`
entries on the parent `HumanoidRigDescription`.


**Type:** DigitsRigDescriptionSide

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Thumb1

The instance mapped to the proximal (first) phalanx of the thumb.


The `Instance` mapped to the proximal (first) phalanx of the thumb.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Thumb1TposeAdjustment

CFrame applied to `Thumb1` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Thumb1` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Thumb2

The instance mapped to the medial (second) phalanx of the thumb.


The `Instance` mapped to the medial (second) phalanx of the thumb.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Thumb2TposeAdjustment

CFrame applied to `Thumb2` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Thumb2` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Thumb3

The instance mapped to the distal (third) phalanx of the thumb.


The `Instance` mapped to the distal (third) phalanx of the thumb.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.Thumb3TposeAdjustment

CFrame applied to `Thumb3` to normalize the joint into its canonical
T-pose orientation before retargeting or solving.


`CoordinateFrame` applied to `Thumb3` to normalize the joint into its
canonical T-pose orientation before retargeting or solving.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.ThumbRange

Motion range vector for the thumb used by the finger solver.


A `Vector3` describing the motion range of the thumb, used by the finger
solver and scalable-property system.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### DigitsRigDescription.ThumbSize

Scale factor for the thumb used by the scalable-property system.


Scale factor for the thumb, used when the rig is scaled through the
scalable-property system.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

## Methods

### DigitsRigDescription:GetFingerControl

Returns the current forward-kinematics control vector for the specified
finger.


Returns the current control `Vector3` for the finger at the given 1-based
index (1 = Thumb … 5 = Pinky). The components are:

- **X** — extension in `[0, 1]`: `0` is fully curled, `1` is fully
  extended.
- **Y** — lateral (side) rotation in `[-1, 1]`.
- **Z** — axial (twist) rotation in `[-1, 1]`.


**Parameters**

- fingerIndex (`int`): 1-based index of the finger to query (1 = Thumb, 2 = Index, 3 =
Middle, 4 = Ring, 5 = Pinky).


**Returns**

- result (`Vector3`): The control [Vector3](../datatypes/Vector3.md) whose X is extension [0, 1], Y is
lateral rotation [-1, 1], and Z is axial rotation [-1, 1].


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### DigitsRigDescription:GetFingerTip

Returns the world-space position of the fingertip for the specified
finger.


Returns the world-space position of the fingertip for the finger at the
given 1-based index (1 = Thumb … 5 = Pinky). Currently always returns
`Vector3.zero`.


**Parameters**

- fingerIndex (`int`): 1-based index of the finger to query (1 = Thumb, 2 = Index, 3 =
Middle, 4 = Ring, 5 = Pinky).


**Returns**

- result (`Vector3`): The world-space [Vector3](../datatypes/Vector3.md) position of the fingertip.
Currently always returns [Vector3.zero](../datatypes/Vector3.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### DigitsRigDescription:SetFingerControl

Drives the three-joint chain of the specified finger using forward
kinematics.


Drives the three-joint chain of the finger at the given 1-based index (1 =
Thumb … 5 = Pinky) using forward kinematics. The `control` components are
clamped before application:

- **X** — extension, clamped to `[0, 1]`.
- **Y** — lateral rotation, clamped to `[-1, 1]` (maps to ±50°).
- **Z** — axial rotation, clamped to `[-1, 1]` (maps to ±50°).

Joint angles for the three phalanges are computed via Ptolemy's theorem
applied to the chain lengths.


**Parameters**

- fingerIndex (`int`): 1-based index of the finger to drive (1 = Thumb, 2 = Index, 3 =
Middle, 4 = Ring, 5 = Pinky).


- control (`Vector3`): A [Vector3](../datatypes/Vector3.md) whose X sets extension [0, 1], Y sets lateral
rotation [-1, 1], and Z sets axial rotation [-1, 1]; each component is
clamped before application.


**Returns**

- result (`()`): void


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### DigitsRigDescription:SetFingerTip

Moves the fingertip of the specified finger toward a world-space target
using inverse kinematics.


Moves the fingertip of the finger at the given 1-based index (1 = Thumb …
5 = Pinky) toward the world-space target `point` using inverse kinematics.
The solver computes the required extension, lateral, and axial control
values and then calls `SetFingerControl` internally.


**Parameters**

- fingerIndex (`int`): 1-based index of the finger to solve (1 = Thumb, 2 = Index, 3 =
Middle, 4 = Ring, 5 = Pinky).


- point (`Vector3`): World-space [Vector3](../datatypes/Vector3.md) target position for the fingertip.


**Returns**

- result (`()`): void


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#digitsrigdescription) — 45 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
