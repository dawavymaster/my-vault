---
title: HumanoidRigDescription — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HumanoidRigDescription.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HumanoidRigDescription

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores the joint mapping, T-pose, and per-joint properties for a 22-joint
bipedal character rig. Joints may be [AnimationConstraint](AnimationConstraint.md),
[Motor6D](Motor6D.md), or [Bone](Bone.md) instances.


Stores the joint mapping, reference T-pose and per-joint properties for a
bipedal `Humanoid` character rig. Each of the 22 joints in the rig hierarchy
can reference an `Instance` (typically a `Motor6D`, `AnimationConstraint` or
`Bone`), define a T-pose adjustment transform, rotation range limits, and
carry a size for volumetric visualization and retargeting. For an example
Blender and Maya rig hierarchy with all optional joints, see
[Character specifications - Advanced R15 rigs](../../../avatar/character-bodies/specifications.md#advanced-r15-rigs).

Use `AutoRig` to automatically populate joint references from a character
model, or assign joints individually. Supports both R6 (6-joint) and R15
(15-joint) rig subsets in addition to the full 22-joint standard set, as well
as rigs with more than 22 joints by mapping the key subset of joints.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Animation

## Properties

### HumanoidRigDescription.Chest

The chest joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the chest joint. This joint is the branch point for the neck
chain and both clavicle chains.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.ChestRangeMax

Maximum rotation limit per axis for the chest joint.


Maximum rotation range in degrees for the chest joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.ChestRangeMin

Minimum rotation limit per axis for the chest joint.


Minimum rotation range in degrees for the chest joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.ChestSize

Volume sphere diameter for the chest joint.


Size of the chest joint's volume sphere, used for rig visualization and
collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.ChestTposeAdjustment

T-pose alignment transform for the chest joint.


Coordinate frame adjustment applied to the chest joint to align it with
the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.HeadBase

The head base joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the head base joint. This is the terminal joint of the head
chain.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.HeadBaseRangeMax

Maximum rotation limit per axis for the head base joint.


Maximum rotation range in degrees for the head base joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.HeadBaseRangeMin

Minimum rotation limit per axis for the head base joint.


Minimum rotation range in degrees for the head base joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.HeadBaseSize

Volume sphere diameter for the head base joint.


Diameter of the head base joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.HeadBaseTposeAdjustment

T-pose alignment transform for the head base joint.


Coordinate frame adjustment applied to the head base joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftAnkle

The left ankle joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left ankle joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftAnkleRangeMax

Maximum rotation limit per axis for the left ankle joint.


Maximum rotation range in degrees for the left ankle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftAnkleRangeMin

Minimum rotation limit per axis for the left ankle joint.


Minimum rotation range in degrees for the left ankle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftAnkleSize

Volume sphere diameter for the left ankle joint.


Diameter of the left ankle joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftAnkleTposeAdjustment

T-pose alignment transform for the left ankle joint.


Coordinate frame adjustment applied to the left ankle joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftClavicle

The left clavicle joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left clavicle (collarbone) joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftClavicleRangeMax

Maximum rotation limit per axis for the left clavicle joint.


Maximum rotation range in degrees for the left clavicle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftClavicleRangeMin

Minimum rotation limit per axis for the left clavicle joint.


Minimum rotation range in degrees for the left clavicle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftClavicleSize

Volume sphere diameter for the left clavicle joint.


Diameter of the left clavicle joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftClavicleTposeAdjustment

T-pose alignment transform for the left clavicle joint.


Coordinate frame adjustment applied to the left clavicle joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftElbow

The left elbow joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left elbow joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftElbowRangeMax

Maximum rotation limit per axis for the left elbow joint.


Maximum rotation range in degrees for the left elbow joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftElbowRangeMin

Minimum rotation limit per axis for the left elbow joint.


Minimum rotation range in degrees for the left elbow joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftElbowSize

Volume sphere diameter for the left elbow joint.


Diameter of the left elbow joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftElbowTposeAdjustment

T-pose alignment transform for the left elbow joint.


Coordinate frame adjustment applied to the left elbow joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftHip

The left hip joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left hip joint. This is the root of the left leg chain.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftHipRangeMax

Maximum rotation limit per axis for the left hip joint.


Maximum rotation range in degrees for the left hip joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftHipRangeMin

Minimum rotation limit per axis for the left hip joint.


Minimum rotation range in degrees for the left hip joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftHipSize

Volume sphere diameter for the left hip joint.


Diameter of the left hip joint's volume sphere, used for rig visualization
and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftHipTposeAdjustment

T-pose alignment transform for the left hip joint.


Coordinate frame adjustment applied to the left hip joint to align it with
the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftKnee

The left knee joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left knee joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftKneeRangeMax

Maximum rotation limit per axis for the left knee joint.


Maximum rotation range in degrees for the left knee joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftKneeRangeMin

Minimum rotation limit per axis for the left knee joint.


Minimum rotation range in degrees for the left knee joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftKneeSize

Volume sphere diameter for the left knee joint.


Diameter of the left knee joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftKneeTposeAdjustment

T-pose alignment transform for the left knee joint.


Coordinate frame adjustment applied to the left knee joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftShoulder

The left shoulder joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left shoulder joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftShoulderRangeMax

Maximum rotation limit per axis for the left shoulder joint.


Maximum rotation range in degrees for the left shoulder joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftShoulderRangeMin

Minimum rotation limit per axis for the left shoulder joint.


Minimum rotation range in degrees for the left shoulder joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftShoulderSize

Volume sphere diameter for the left shoulder joint.


Diameter of the left shoulder joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftShoulderTposeAdjustment

T-pose alignment transform for the left shoulder joint.


Coordinate frame adjustment applied to the left shoulder joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftToeBase

The left toe base joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left toe base joint. This is the terminal joint of the
left leg chain.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftToeBaseRangeMax

Maximum rotation limit per axis for the left toe base joint.


Maximum rotation range in degrees for the left toe base joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftToeBaseRangeMin

Minimum rotation limit per axis for the left toe base joint.


Minimum rotation range in degrees for the left toe base joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftToeBaseSize

Volume sphere diameter for the left toe base joint.


Diameter of the left toe base joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftToeBaseTposeAdjustment

T-pose alignment transform for the left toe base joint.


Coordinate frame adjustment applied to the left toe base joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftWrist

The left wrist joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the left wrist joint. This is the terminal joint of the left
arm chain.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftWristRangeMax

Maximum rotation limit per axis for the left wrist joint.


Maximum rotation range in degrees for the left wrist joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftWristRangeMin

Minimum rotation limit per axis for the left wrist joint.


Minimum rotation range in degrees for the left wrist joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftWristSize

Volume sphere diameter for the left wrist joint.


Diameter of the left wrist joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.LeftWristTposeAdjustment

T-pose alignment transform for the left wrist joint.


Coordinate frame adjustment applied to the left wrist joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.Neck

The neck joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the neck joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.NeckRangeMax

Maximum rotation limit per axis for the neck joint.


Maximum rotation range in degrees for the neck joint along each local axis
(X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.NeckRangeMin

Minimum rotation limit per axis for the neck joint.


Minimum rotation range in degrees for the neck joint along each local axis
(X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.NeckSize

Volume sphere diameter for the neck joint.


Diameter of the neck joint's volume sphere, used for rig visualization and
collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.NeckTposeAdjustment

T-pose alignment transform for the neck joint.


Coordinate frame adjustment applied to the neck joint to align it with the
T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.OriginOffset

Offset of the rig origin from the character model's primary part.


Coordinate frame offset of the rig origin relative to the character
model's primary part. Adjusts where the rig hierarchy is anchored within
the character.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation", "PluginOrOpenCloud"]

### HumanoidRigDescription.RightAnkle

The right ankle joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right ankle joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightAnkleRangeMax

Maximum rotation limit per axis for the right ankle joint.


Maximum rotation range in degrees for the right ankle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightAnkleRangeMin

Minimum rotation limit per axis for the right ankle joint.


Minimum rotation range in degrees for the right ankle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightAnkleSize

Volume sphere diameter for the right ankle joint.


Diameter of the right ankle joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightAnkleTposeAdjustment

T-pose alignment transform for the right ankle joint.


Coordinate frame adjustment applied to the right ankle joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightClavicle

The right clavicle joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right clavicle (collarbone) joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightClavicleRangeMax

Maximum rotation limit per axis for the right clavicle joint.


Maximum rotation range in degrees for the right clavicle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightClavicleRangeMin

Minimum rotation limit per axis for the right clavicle joint.


Minimum rotation range in degrees for the right clavicle joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightClavicleSize

Volume sphere diameter for the right clavicle joint.


Diameter of the right clavicle joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightClavicleTposeAdjustment

T-pose alignment transform for the right clavicle joint.


Coordinate frame adjustment applied to the right clavicle joint to align
it with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightElbow

The right elbow joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right elbow joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightElbowRangeMax

Maximum rotation limit per axis for the right elbow joint.


Maximum rotation range in degrees for the right elbow joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightElbowRangeMin

Minimum rotation limit per axis for the right elbow joint.


Minimum rotation range in degrees for the right elbow joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightElbowSize

Volume sphere diameter for the right elbow joint.


Diameter of the right elbow joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightElbowTposeAdjustment

T-pose alignment transform for the right elbow joint.


Coordinate frame adjustment applied to the right elbow joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightHip

The right hip joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right hip joint. This is the root of the right leg chain.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightHipRangeMax

Maximum rotation limit per axis for the right hip joint.


Maximum rotation range in degrees for the right hip joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightHipRangeMin

Minimum rotation limit per axis for the right hip joint.


Minimum rotation range in degrees for the right hip joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightHipSize

Volume sphere diameter for the right hip joint.


Diameter of the right hip joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightHipTposeAdjustment

T-pose alignment transform for the right hip joint.


Coordinate frame adjustment applied to the right hip joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightKnee

The right knee joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right knee joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightKneeRangeMax

Maximum rotation limit per axis for the right knee joint.


Maximum rotation range in degrees for the right knee joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightKneeRangeMin

Minimum rotation limit per axis for the right knee joint.


Minimum rotation range in degrees for the right knee joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightKneeSize

Volume sphere diameter for the right knee joint.


Diameter of the right knee joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightKneeTposeAdjustment

T-pose alignment transform for the right knee joint.


Coordinate frame adjustment applied to the right knee joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightShoulder

The right shoulder joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right shoulder joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightShoulderRangeMax

Maximum rotation limit per axis for the right shoulder joint.


Maximum rotation range in degrees for the right shoulder joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightShoulderRangeMin

Minimum rotation limit per axis for the right shoulder joint.


Minimum rotation range in degrees for the right shoulder joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightShoulderSize

Volume sphere diameter for the right shoulder joint.


Diameter of the right shoulder joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightShoulderTposeAdjustment

T-pose alignment transform for the right shoulder joint.


Coordinate frame adjustment applied to the right shoulder joint to align
it with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightToeBase

The right toe base joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right toe base joint. This is the terminal joint of the
right leg chain.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightToeBaseRangeMax

Maximum rotation limit per axis for the right toe base joint.


Maximum rotation range in degrees for the right toe base joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightToeBaseRangeMin

Minimum rotation limit per axis for the right toe base joint.


Minimum rotation range in degrees for the right toe base joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightToeBaseSize

Volume sphere diameter for the right toe base joint.


Diameter of the right toe base joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightToeBaseTposeAdjustment

T-pose alignment transform for the right toe base joint.


Coordinate frame adjustment applied to the right toe base joint to align
it with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightWrist

The right wrist joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the right wrist joint. This is the terminal joint of the
right arm chain.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightWristRangeMax

Maximum rotation limit per axis for the right wrist joint.


Maximum rotation range in degrees for the right wrist joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightWristRangeMin

Minimum rotation limit per axis for the right wrist joint.


Minimum rotation range in degrees for the right wrist joint along each
local axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightWristSize

Volume sphere diameter for the right wrist joint.


Diameter of the right wrist joint's volume sphere, used for rig
visualization and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RightWristTposeAdjustment

T-pose alignment transform for the right wrist joint.


Coordinate frame adjustment applied to the right wrist joint to align it
with the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.Root

The root joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the root joint, which is the base of the entire rig
hierarchy. The waist, left hip, and right hip chains all originate from
this joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RootRangeMax

Maximum rotation limit per axis for the root joint.


Maximum rotation range in degrees for the root joint along each local axis
(X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RootRangeMin

Minimum rotation limit per axis for the root joint.


Minimum rotation range in degrees for the root joint along each local axis
(X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RootSize

Volume sphere diameter for the root joint.


Diameter of the root joint's volume sphere, used for rig visualization and
collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.RootTposeAdjustment

T-pose alignment transform for the root joint.


Coordinate frame adjustment applied to the root joint to align it with the
T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.Spine

The spine joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the spine joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.SpineRangeMax

Maximum rotation limit per axis for the spine joint.


Maximum rotation range in degrees for the spine joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.SpineRangeMin

Minimum rotation limit per axis for the spine joint.


Minimum rotation range in degrees for the spine joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.SpineSize

Volume sphere diameter for the spine joint.


Diameter of the spine joint's volume sphere, used for rig visualization
and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.SpineTposeAdjustment

T-pose alignment transform for the spine joint.


Coordinate frame adjustment applied to the spine joint to align it with
the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.Waist

The waist joint instance in the rig hierarchy.


The [Motor6D](Motor6D.md), [AnimationConstraint](AnimationConstraint.md), or [Bone](Bone.md) joint
instance for the waist joint.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Mapping

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.WaistRangeMax

Maximum rotation limit per axis for the waist joint.


Maximum rotation range in degrees for the waist joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.WaistRangeMin

Minimum rotation limit per axis for the waist joint.


Minimum rotation range in degrees for the waist joint along each local
axis (X, Y, Z).


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Range

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.WaistSize

Volume sphere diameter for the waist joint.


Diameter of the waist joint's volume sphere, used for rig visualization
and collision.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Size

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

### HumanoidRigDescription.WaistTposeAdjustment

T-pose alignment transform for the waist joint.


Coordinate frame adjustment applied to the waist joint to align it with
the T-pose reference orientation.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Tpose

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

## Methods

### HumanoidRigDescription:GetJointFromName

Returns the joint instance associated with the given name string.


Returns the joint instance associated with the given joint name. Accepts
both standard joint names (e.g., `"LeftShoulder"`) and R15 body part names
(e.g., `"LeftLowerLeg"`). Name matching is case-insensitive. Returns `nil`
if no joint with the given name is mapped.


**Parameters**

- name (`string`): string


**Returns**

- result (`Instance`): Instance


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Animation"]

### HumanoidRigDescription:GetJointNames

Returns the full set of 22 standard joint names in hierarchy order.


Returns an array of all 22 standard joint name strings for this rig
description, in hierarchy order: Root, Waist, Spine, Chest, Neck,
HeadBase, LeftClavicle, LeftShoulder, LeftElbow, LeftWrist, RightClavicle,
RightShoulder, RightElbow, RightWrist, LeftHip, LeftKnee, LeftAnkle,
LeftToeBase, RightHip, RightKnee, RightAnkle, RightToeBase.


**Returns**

- result (`Array`): Array


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Animation"]

### HumanoidRigDescription:GetR15JointNames

Returns the 15 joint names used by R15 rigs.


Returns an array of the 15 joint name strings used by R15 rigs: Root,
Waist, Neck, LeftShoulder, LeftElbow, LeftWrist, RightShoulder,
RightElbow, RightWrist, LeftHip, LeftKnee, LeftAnkle, RightHip, RightKnee,
RightAnkle.


**Returns**

- result (`Array`): Array


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Animation"]

### HumanoidRigDescription:GetR6JointNames

Returns the 6 joint names used by R6 rigs.


Returns an array of the 6 joint name strings used by R6 rigs: Root, Neck,
LeftShoulder, RightShoulder, LeftHip, RightHip.


**Returns**

- result (`Array`): Array


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#humanoidrigdescription) — 115 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
