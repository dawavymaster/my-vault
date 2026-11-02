---
title: PVInstance — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PVInstance.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PVInstance.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PVInstance

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PVInstance.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract class for all objects that have a physical location in the world.


A [PVInstance](PVInstance.md) is an abstract class that cannot be created. It is the
base for all objects that have a physical location in the world.


**Inherits:** [Instance](Instance.md)

**Descendants:** [Camera](Camera.md), [BasePart](BasePart.md), [Model](Model.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### PVInstance.Origin

Editor-only property that reads and sets the world [CFrame](../datatypes/CFrame.md) of
the [PVInstance](PVInstance.md)'s pivot, moving the entire instance when changed
from the Studio Properties window.


Editor-only property, shown in the Studio Properties window as **Origin
Position** and **Origin Orientation** under **Transform**. Its value is
the world-space [CFrame](../datatypes/CFrame.md) of the instance's pivot; reading it
returns the same [CFrame](../datatypes/CFrame.md) as [PVInstance:GetPivot()](PVInstance.md). It
has no stored value of its own and always reflects the current pivot.

Setting it from the Properties window moves the whole instance so its
pivot lands at the new [CFrame](../datatypes/CFrame.md), much like
[PVInstance:PivotTo()](PVInstance.md). Editing through the Properties window
temporarily disables [WeldConstraints](WeldConstraint.md) to other
objects for the move; `PivotTo` does not modify joints.

Not available to scripts; use [PVInstance:GetPivot()](PVInstance.md) and
[PVInstance:PivotTo()](PVInstance.md) at runtime instead.


**Type:** CFrame

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

### PVInstance.Pivot Offset

Editor-only property that displays and edits the pivot's [CFrame](../datatypes/CFrame.md)
relative to the instance, moving only the pivot and leaving the instance
in place.


Editor-only property, shown in the Studio Properties window as **Pivot
Position** and **Pivot Orientation** under **Pivot**. It is the
[CFrame](../datatypes/CFrame.md) of the pivot relative to the instance's own frame.

Changing it from the Properties window moves the pivot relative to the
instance while leaving the instance in place, unlike `Origin`, which moves
the whole instance. For a [BasePart](BasePart.md), the offset defaults to the
identity [CFrame](../datatypes/CFrame.md), so the pivot coincides with the part's center.
For a [Model](Model.md), this property appears only when the model has a
[PrimaryPart](Model.md); it then reflects and edits that
part's [PivotOffset](BasePart.md), and
[Model:GetPivot()](Model.md) aliases the primary part's pivot.

Not available to scripts; scripts read and write the equivalent through
the concrete class, such as [BasePart.PivotOffset](BasePart.md).


**Type:** CFrame

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Pivot

**Serialization:** {"can_load": false, "can_save": false}

## Methods

### PVInstance:GetPivot

Gets the pivot of a [PVInstance](PVInstance.md).


This function gets the pivot of a [PVInstance](PVInstance.md). This is often used
with [PVInstance:PivotTo()](PVInstance.md) to move a model.

[Models](Model.md) and [BaseParts](BasePart.md) are both
[PVInstances](PVInstance.md) ("Position Velocity Instances") and so both
have this function.


**Code Samples:** ["simple-character-teleportation"]

**Returns**

- result (`CFrame`): The world-space [CFrame](../datatypes/CFrame.md) of the instance's pivot.


**Security:** None

**Thread Safety:** Safe

**Simulationaccess:** true

### PVInstance:PivotTo

Transforms the [PVInstance](PVInstance.md) along with all of its descendant
[PVInstances](PVInstance.md) such that the pivot is now located at the
specified [CFrame](../datatypes/CFrame.md).


Transforms the [PVInstance](PVInstance.md) along with all of its descendant
[PVInstances](PVInstance.md) such that the pivot is now located at the
specified [CFrame](../datatypes/CFrame.md). This is the primary function that should be
used to move [Models](Model.md) via scripting.

[BaseParts](BasePart.md) are moved in this way by having their
[CFrame](../datatypes/CFrame.md) transformed by the necessary offset.
[Models](Model.md) are moved in this way by having their
[Model.WorldPivot](Model.md) transformed by the necessary offset.

Note that for efficiency purposes, [Object.Changed](Object.md) events are not
fired for [Position](BasePart.md) and
[Orientation](BasePart.md) of [BaseParts](BasePart.md)
moved in this way; they are only fired for [CFrame](../datatypes/CFrame.md).

When calling [PivotTo](PVInstance.md) on [Models](Model.md),
the offsets of the descendant parts and models are cached, such that
subsequent calls to [PivotTo](PVInstance.md) on the same model
do not accumulate floating point drift between the parts making up the
model.

[Models](Model.md) and [BaseParts](BasePart.md) are both
[PVInstances](PVInstance.md) ("Position Velocity Instances") and so both
have this function.


**Code Samples:** ["simple-character-teleportation"]

**Parameters**

- targetCFrame (`CFrame`): The [CFrame](../datatypes/CFrame.md) that the [PVInstance](PVInstance.md) pivot should equal
after moving it.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pvinstance) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
