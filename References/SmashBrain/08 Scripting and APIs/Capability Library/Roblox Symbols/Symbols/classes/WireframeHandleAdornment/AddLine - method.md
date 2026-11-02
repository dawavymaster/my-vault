---
title: WireframeHandleAdornment:AddLine — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WireframeHandleAdornment/methods/WireframeHandleAdornment:AddLine
owner: WireframeHandleAdornment
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WireframeHandleAdornment.yaml
source_sha256: e2310908bf1bb1b0eae9a3c2961890b73e4baee2cc28d12c21d8748847546e44
member_sha256: 15f633420803caececa6b2c74a6c20c4b451372b44952a79f978ede1a906bcf9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WireframeHandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WireframeHandleAdornment:AddLine — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WireframeHandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wireframehandleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md).

### Declaration

```text
WireframeHandleAdornment:AddLine(from: Vector3, to: Vector3) -> ()
```

Adds a line to the wireframe adornment from a starting point to an ending
point relative to the center of the
[Adornee](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WireframeHandleAdornment.md).

This method adds a line to the wireframe adornment from a starting point
to an ending point, both defined as a [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) relative to the
center of the [Adornee](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WireframeHandleAdornment.md).

Note that you can make a multicolor wireframe by changing the adornment's
[Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WireframeHandleAdornment.md) property before new lines
are drawn via [AddLine()](AddLine%20-%20method.md), as
demonstrated in the following code sample.

### Parameters

**from** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Starting point of the line.

**to** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Ending point of the line.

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
    "Basic",
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "WireframeHandleAdornment-Multicolor"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WireframeHandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WireframeHandleAdornment#AddLine) · [Exact member record](../../../Records/Members/3d09246dcd199697f248.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
