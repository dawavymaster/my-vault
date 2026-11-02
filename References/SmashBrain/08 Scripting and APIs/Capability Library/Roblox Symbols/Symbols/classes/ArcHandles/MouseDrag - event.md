---
title: ArcHandles.MouseDrag — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ArcHandles/events/ArcHandles.MouseDrag
owner: ArcHandles
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ArcHandles.yaml
source_sha256: 486733bcdddc9ee17a42715b3d1437429703a62ae3b1d44c784e18460d35c463
member_sha256: af3d3821e2c650480b58e78bfd99ae1fbeae875519108a2e4411bbc1e8f934d1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ArcHandles.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ArcHandles.MouseDrag — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ArcHandles.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#archandles) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandlesBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandlesBase.md).

### Declaration

```text
ArcHandles.MouseDrag(axis: Axis, relativeAngle: float, deltaRadius: float)
```

Fired when the mouse moves while the MouseButton1Down event has fired, but
the left mouse button has not been released yet.

### Parameters

**axis** — `Axis` — [Axis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Axis.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Axis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Axis.md) (`X`, `Y`, or `Z`) of the arc handle being dragged.

**relativeAngle** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The angle, in radians, that the handle has rotated around its axis
relative to the start of the drag.

**deltaRadius** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The change in radius (the cursor's distance from the handle's center)
relative to the start of the drag.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Basic",
    "UI",
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ArcHandles.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ArcHandles#MouseDrag) · [Exact member record](../../../Records/Members/772a3702a01e27257bd5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
