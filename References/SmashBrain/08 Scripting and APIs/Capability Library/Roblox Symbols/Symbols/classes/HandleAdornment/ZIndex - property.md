---
title: HandleAdornment.ZIndex — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HandleAdornment/properties/HandleAdornment.ZIndex
owner: HandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HandleAdornment.yaml
source_sha256: 01e670cfb8bccd916427517dffc1c35bf23a43e15b62157d5a3a2d78ac1dc6a7
member_sha256: 58474a0f3584546612e1fc02c3cdbf455cdafa77c1357b147fc442e0d9db06ae
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HandleAdornment.ZIndex — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#handleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [PVAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVAdornment.md).

### Declaration

```text
HandleAdornment.ZIndex: int
```

Determines the draw order of this [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md) when
[AlwaysOnTop](AlwaysOnTop%20-%20property.md) is `true`.

Only applies if [AlwaysOnTop](AlwaysOnTop%20-%20property.md) is `true`
and determines the draw order of this [HandleAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md) relative to
other adornments. It does not relate to the
[ZIndex](../GuiObject/ZIndex%20-%20property.md) property for [GuiObjects](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

Valid values are from `-1` to `10` with higher values drawing on top (in
front) of lesser values. This drawing order will be respected even if an
adornment is in front of or behind another adornment in the 3D space.

As an exception, setting [ZIndex](ZIndex%20-%20property.md) to `-1` or
[AlwaysOnTop](AlwaysOnTop%20-%20property.md) to `false` will cause the
adornment to appear either in front of or behind other adornments and
objects based on their relative position in the 3D space.

**Type:** `int`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Basic",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HandleAdornment#ZIndex) · [Exact member record](../../../Records/Members/f63f2aedc25aa10a2929.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
