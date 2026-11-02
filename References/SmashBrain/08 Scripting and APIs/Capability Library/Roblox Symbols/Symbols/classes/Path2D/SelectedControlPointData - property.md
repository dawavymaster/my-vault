---
title: Path2D.SelectedControlPointData — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Path2D/properties/Path2D.SelectedControlPointData
owner: Path2D
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Path2D.yaml
source_sha256: b0394274e6fb7bae16d29896d4ce5d75e7a44bd101f62aa5263e0a74a1764e49
member_sha256: 925f3227f7bcba22fe11d51ddb3af85dcdfe4f17bec435ad221b3e83faa70fbb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path2D.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Path2D.SelectedControlPointData — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path2D.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#path2d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase.md).

### Declaration

```text
Path2D.SelectedControlPointData: Path2DControlPoint
```

[Path2DControlPoint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Path2DControlPoint.md) data type representing the currently
selected control point.

A read-only computed property that returns the
[Path2DControlPoint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Path2DControlPoint.md) at the index specified by
[Path2D.SelectedControlPoint](SelectedControlPoint%20-%20property.md). If the path has no control points,
returns a default-constructed [Path2DControlPoint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Path2DControlPoint.md) (position and
tangents all at `{0, 0, 0, 0}`).

**Type:** `Path2DControlPoint` — [Path2DControlPoint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Path2DControlPoint.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxScriptSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Control Points",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path2D.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Path2D#SelectedControlPointData) · [Exact member record](../../../Records/Members/4830f66b0626dfdee6c2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
