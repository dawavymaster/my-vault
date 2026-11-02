---
title: Dragger:MouseDown — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Dragger/methods/Dragger:MouseDown
owner: Dragger
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Dragger.yaml
source_sha256: d70906968327e6f21c2d448d4b0bed4247d9516a623d74f83d22f9ea73c61839
member_sha256: 8e6dceeb83b0d3dd8dc68ac8ce6c006ac0735466eb5c6f548530b5929e9b2c37
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Dragger:MouseDown — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Dragger.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#dragger) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

**Owner deprecation notice:**

This class has been deprecated, as it does not work well with
[FilteringEnabled](../Workspace/FilteringEnabled%20-%20property.md), and should not be used in
new work.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Dragger:MouseDown(mousePart: Instance, pointOnMousePart: Vector3, parts: Instances) -> ()
```

Initializes a dragging action, specifying which parts to use when
dragging.

Initializes a dragging action by registering the parts to drag and the
point on the mouse part where the interaction began. This method does not
immediately begin moving parts; actual movement starts on a subsequent
[Dragger:MouseMove()](MouseMove%20-%20method.md) call once the mouse has moved beyond a
break-free threshold (half the current grid snap distance).

`mousePart` must be a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) that is both a member of `parts`
and a descendant of [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md). Calling this method while a drag is
already active (before [Dragger:MouseUp()](MouseUp%20-%20method.md)) throws an error. While a
drag is pending, camera mouse-pan is disabled so that mouse movement
applies to the drag instead of the viewport.

### Parameters

**mousePart** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) under the mouse that serves as the drag handle.
Must be a member of `parts` and must be in the [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md).

**pointOnMousePart** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) in the local coordinate space of `mousePart`
indicating where the mouse initially contacted the part.

**parts** — `Instances`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) to move together during the
drag. Must include `mousePart` and contain at least one element.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Dragger.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Dragger#MouseDown) · [Exact member record](../../../Records/Members/35e83c9e6414c6200391.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
