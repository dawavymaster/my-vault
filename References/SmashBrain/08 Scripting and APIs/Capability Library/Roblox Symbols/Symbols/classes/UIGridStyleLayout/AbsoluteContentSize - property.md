---
title: UIGridStyleLayout.AbsoluteContentSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIGridStyleLayout/properties/UIGridStyleLayout.AbsoluteContentSize
owner: UIGridStyleLayout
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
source_sha256: ddbf9e453f12aeecc622b1ecb28c34f4d2db281b1e7469d7aec3eb5ba0163443
member_sha256: 83d541b278d3f53f033b1473f1dcd569d6cc551288f4efcf88ba59ccf383e553
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIGridStyleLayout.AbsoluteContentSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uigridstylelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [UILayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UILayout.md).

### Declaration

```text
UIGridStyleLayout.AbsoluteContentSize: Vector2
```

The absolute size of space being taken up by the grid layout.

The **AbsoluteContentSize** property of a [UIGridStyleLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md)
reveals how much space the elements of the grid are taking up, including
any padding created by the grid. This property is particularly useful to
size containers of grids such as [Frames](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Frame.md) to make sure they
aren't any larger than the grid itself.

This property updates as soon as it's read. It will not fire a
[Object.Changed](../Object/Changed%20-%20event.md) event immediately after the UI has changed, but if
the value is read, it will become current and a [Object.Changed](../Object/Changed%20-%20event.md)
event will fire on the next render step.

**Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "Unsafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout#AbsoluteContentSize) · [Exact member record](../../../Records/Members/bda6bbbbf9e6f5ccbb45.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
