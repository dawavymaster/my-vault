---
title: Handles.MouseDrag — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Handles/events/Handles.MouseDrag
owner: Handles
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Handles.yaml
source_sha256: 1e914ef5533a96df9f80497d1215308e12dbca09ff2e86e9e5b9eca3b7d336c5
member_sha256: fe44034dd7dd0c8a0b8233daa630b7fc41153b0f005c17fdaaff429f50f0fd6c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Handles.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Handles.MouseDrag — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Handles.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#handles) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandlesBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandlesBase.md).

### Declaration

```text
Handles.MouseDrag(face: NormalId, distance: float)
```

Fired when the mouse moves while the MouseButton1Down event has fired, but
the left mouse button has not been released yet.

### Parameters

**face** — `NormalId` — [NormalId](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/NormalId.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [NormalId](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/NormalId.md) of the face whose handle is being dragged.

**distance** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The signed distance, in studs, that the mouse has been dragged along
the handle's axis since [Handles.MouseButton1Down](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Handles.md) fired.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Handles.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Handles#MouseDrag) · [Exact member record](../../../Records/Members/6e49b937f0054034a160.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
