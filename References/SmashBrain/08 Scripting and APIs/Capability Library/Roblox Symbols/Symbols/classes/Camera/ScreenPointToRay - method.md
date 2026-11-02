---
title: Camera:ScreenPointToRay — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Camera/methods/Camera:ScreenPointToRay
owner: Camera
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Camera.yaml
source_sha256: 2a0c038e5cb21dbc34610adc5be64bbe604e8222a83edf2cc2b2b08c779c0ee6
member_sha256: b6fb08ea21818de0723ace68323240ebe7e2e0a3f0b13fd01cd9e1a9b702b59d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Camera:ScreenPointToRay — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#camera) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
Camera:ScreenPointToRay(x: float, y: float, depth: float = 0) -> Ray
```

Creates a unit [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) from a position on the screen (in pixels),
at a set depth from the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) orientated in the camera's
direction. Accounts for the GUI inset.

This method creates a unit [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) from a 2D position on the screen
(defined in pixels), accounting for the GUI inset. The [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md)
originates from the [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) equivalent of the 2D position in
the world at the given depth (in studs) away from the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md).

As this method acknowledges the GUI inset, the offset applied to GUI
elements (such as from the top bar) is accounted for. This means the
screen position specified will start in the top left corner below the top
bar. For an otherwise identical method that does not account for the GUI
offset, use [ViewportPointToRay()](ViewportPointToRay%20-%20method.md).

As the [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) created is a unit ray, it is only one stud long. To
create a longer ray, you can do the following:

```lua
local camera = workspace.CurrentCamera
local length = 500
local unitRay = camera:ScreenPointToRay(100, 100)
local extendedRay = Ray.new(unitRay.Origin, unitRay.Direction * length)
```

This method only works for the current [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) camera. Other
cameras, such as those you create for a [ViewportFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ViewportFrame.md), have an
initial viewport size of 
`(1, 1)`
 and are
only updated after you set them to [Workspace.CurrentCamera](../Workspace/CurrentCamera%20-%20property.md). The
mismatch in viewport size causes the camera to return a ray with an
incorrect [Ray.Direction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md).

### Parameters

**x** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The position on the **X** axis, in pixels, of the screen point at
which to originate the [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md). This position accounts for the
GUI inset.

**y** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The position on the **Y** axis, in pixels, of the screen point at
which to originate the [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md). This position accounts for the
GUI inset.

**depth** — `float`

Default field: `0`.

The depth from the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md), in studs, from which to offset the
origin of the [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md).

### Returns

**Result 1** — `Ray` — [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md)

A unit [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md), originating from the equivalent
[Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) world position of the given screen coordinates at
the given depth away from the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md). This ray is orientated
in the direction of the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Camera#ScreenPointToRay) · [Exact member record](../../../Records/Members/f3601734a405546dbda6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
