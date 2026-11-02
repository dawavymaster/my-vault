---
title: WeldConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WeldConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WeldConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WeldConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WeldConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Connects two [BaseParts](BasePart.md) together such that their relative
position and orientation remain the same.


**WeldConstraint** connects two [BaseParts](BasePart.md) and ensures they
stay in the same relative position/orientation to each other, meaning that if
one part moves, the other moves the same amount. Even if the two parts are not
touching, they can be welded together.

The most common way to create a weld constraint is by selecting **Weld**
through Studio's **Create** menu in the toolbar's **Model** tab.

Note that this tool behaves differently depending on how many
[BaseParts](BasePart.md) are selected when the tool is activated:

- If no [BaseParts](BasePart.md) are selected, the next two
  [BaseParts](BasePart.md) clicked will be connected by a new
  [WeldConstraint](WeldConstraint.md). If the same [BasePart](BasePart.md) is clicked twice, no
  constraint will be created.
- If one [BasePart](BasePart.md) is already selected, the next [BasePart](BasePart.md)
  clicked will be connected to the selected one with a new
  [WeldConstraint](WeldConstraint.md).
- If multiple [BaseParts](BasePart.md) are selected, those which are
  touching or overlapping will be automatically welded together by new
  [WeldConstraints](WeldConstraint.md).

#### Repositioning Behavior

Moving a welded [BasePart](BasePart.md) behaves differently depending on whether the
part was moved through its [Position](BasePart.md) or through its
[CFrame](../datatypes/CFrame.md).

- If a welded part's [Position](BasePart.md) is updated, that part
  will move but none of the connected parts will move with it. The weld will
  recalculate the offset from the other parts based on the moved part's new
  position.

- If a welded part's [CFrame](../datatypes/CFrame.md) is updated, that part will move **and**
  all of the connected parts will also move, ensuring they maintain the same
  offset as when the weld was created.


**Inherits:** [Instance](Instance.md)

**Memory Category:** BaseParts

## Properties

### WeldConstraint.Active

Indicates if the WeldConstraint is currently active in the world.


True if the WeldConstraint is currently active in the world.

If the WeldConstraint or one of its parts is not in [Workspace](Workspace.md) the
weld will be inactive.

Rigid joints like [Weld](Weld.md), [Snap](Snap.md), [WeldConstraint](WeldConstraint.md),
[Motor](Motor.md), or [Motor6D](Motor6D.md) may also be disabled due to conflicts
with other rigid joints, such as joints between the same two parts or
indirect cycles in the weld graph. Joints disabled this way may be
re-enabled later when another joint or part is added or removed.

Duplicate WeldConstraints do not conflict because WeldConstraints derive
their internal CFrames from the relative positions of their parts when
they are enabled and all update when [BasePart.Position](BasePart.md) or
[BasePart.Orientation](BasePart.md) is set on a part. The spanning tree may still
disable them if they are redundant or form a cycle.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WeldConstraint.Enabled

Toggles the constraint on and off.


The **Enabled** property of a [WeldConstraint](WeldConstraint.md) sets whether the
constraint is active or not. When this property is set to true, if the
constraint's [WeldConstraint.Part0](WeldConstraint.md) and [WeldConstraint.Part1](WeldConstraint.md)
properties are set, then the constraint will ensure that its two connected
parts will be locked together.


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WeldConstraint.Part0

The first part connected by the constraint.


The `Part0` and [WeldConstraint.Part1](WeldConstraint.md) properties of a
[WeldConstraint](WeldConstraint.md) set which two [BasePart](BasePart.md) the weld connects.
As soon as both properties are set and the weld is
[WeldConstraint.Enabled](WeldConstraint.md), the weld will lock the two parts together.

If `Part0` or `Part1` are ever set to new parts, then the `WeldConstraint`
will instantly link the new part. The old part will no longer be
constrained.


**Code Samples:** ["WeldConstraint-Part0"]

**Type:** BasePart

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

### WeldConstraint.Part1

The second part connected by the constraint.


The [WeldConstraint.Part0](WeldConstraint.md) and `Part1` properties of a
[WeldConstraint](WeldConstraint.md) set which two [BasePart](BasePart.md) the weld connects.
As soon as both properties are set and the weld is
[WeldConstraint.Enabled](WeldConstraint.md), the weld will lock the two parts together.

If `Part0` or `Part1` are ever set to new parts, then the `WeldConstraint`
will instantly link the new part. The old part will no longer be
constrained.


**Code Samples:** ["WeldConstraint-Part1"]

**Type:** BasePart

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Physics"]

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#weldconstraint) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
