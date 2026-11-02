---
title: JointInstance — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/JointInstance.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/JointInstance.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# JointInstance

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/JointInstance.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for joints.


`JointInstance` is the base class for joints such as [Welds](Weld.md) and
[Motors](Motor.md).

[Weld](Weld.md), [WeldConstraint](WeldConstraint.md), [Motor](Motor.md), and [Motor6D](Motor6D.md) all
combine multiple parts into the same
[assembly](../../../physics/assemblies.md). Every assembly has a root part
([BasePart:GetRootPart()](https://create.roblox.com/docs/reference/engine/classes/BasePart.md%29) and when
[C0](https://create.roblox.com/docs/reference/engine/classes/JointInstance.md%29/%5BC1%5D%28JointInstance) of a
[JointInstance](JointInstance.md) is modified, the root part will stay where it was.

Welds do not have any directionality. You can imagine rigid joints forming a
tree branching down from the root part. All the parts down the tree from root
will move, and their welded "children" in this tree will move with them.


**Inherits:** [Instance](Instance.md)

**Descendants:** [DynamicRotate](DynamicRotate.md), [Glue](Glue.md), [ManualSurfaceJointInstance](ManualSurfaceJointInstance.md), [Motor](Motor.md), [Rotate](Rotate.md), [Snap](Snap.md), [VelocityMotor](VelocityMotor.md), [Weld](Weld.md)

**Tags:** ["NotCreatable"]

**Memory Category:** BaseParts

## Properties

### JointInstance.Active

Determines if the joint is currently active in the world.


This property determines if the joint is currently active in the world.

If the [JointInstance](JointInstance.md) is not in [Workspace](Workspace.md) or
[JointsService](JointsService.md), or one of its parts is not in [Workspace](Workspace.md),
the joint will be inactive.

Rigid joints like [Weld](Weld.md), [Snap](Snap.md), [WeldConstraint](WeldConstraint.md),
[Motor](Motor.md), or [Motor6D](Motor6D.md) may also be disabled due to conflicts
with other rigid joints, such as joints between the same two parts or
indirect cycles in the weld graph. Joints disabled this way may be
re-enabled later when another joint or part is added or removed.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

### JointInstance.C0

Determines how the offset point is attached to
[JointInstance.Part0](JointInstance.md).


`C0` is the position aspect of the orientation between two parts in a
weld. [Part0](JointInstance.md) and
[Part1](JointInstance.md) move accordingly to this value, which
denotes their respective positions.

When animating a [Motor6D](Motor6D.md), it's recommended to tween its
[Transform](Motor6D.md) property instead of `C0`.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### JointInstance.C1

Subtracted from the [C0](JointInstance.md) property to create an
offset point for [Part1](JointInstance.md).


This property is subtracted from the [C0](JointInstance.md) property
to create an offset point for [Part1](JointInstance.md).

When animating a [Motor6D](Motor6D.md), it's recommended to tween its
[Transform](Motor6D.md) property instead of `C1`.


**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### JointInstance.Enabled

Sets whether the joint is active or not.


This property sets whether the joint is active or not.

When this property is set to `true` and the joint's
[Part0](JointInstance.md) and [Part1](JointInstance.md)
properties are set, the joint will ensure that its two parts will be
connected and behave according to joint type.

See also [Active](JointInstance.md) which determines if the joint
is currently active in the world.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### JointInstance.Part0

The first [BasePart](BasePart.md) that the joint connects.


This property indicates the first [BasePart](BasePart.md) that the joint
connects.


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### JointInstance.Part1

The second [BasePart](BasePart.md) that the joint connects.


This property indicates the second [BasePart](BasePart.md) that the joint
connects.


**Type:** BasePart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Physics"]

### JointInstance.part1

**Type:** BasePart

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This deprecated property is a variant of `Class.JointInstance.Part1|Part1`
which should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Physics"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#jointinstance) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
