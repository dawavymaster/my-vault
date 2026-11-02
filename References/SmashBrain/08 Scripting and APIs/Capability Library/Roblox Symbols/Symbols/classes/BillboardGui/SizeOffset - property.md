---
title: BillboardGui.SizeOffset — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BillboardGui/properties/BillboardGui.SizeOffset
owner: BillboardGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BillboardGui.yaml
source_sha256: 290164a76e3434042cf921e23f1f54b7b0a82de4a085dee7734408e363e33d16
member_sha256: ba6c2b0f1931178872bd8482cff7d772b05a98c2f2e6dc897f380fccd3855529
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BillboardGui.SizeOffset — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#billboardgui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
BillboardGui.SizeOffset: Vector2
```

A 2D offset in size-relative units that acts like an anchor point.

A 2D offset in size-relative units that acts like an anchor point. This
can be used similarly to the [GuiObject.AnchorPoint](../GuiObject/AnchorPoint%20-%20property.md) property, but
the values are different.

<table size="small">
<thead>
<th>Size Offset</th>
<th>Explanation</th>
</thead>
<tbody>
<tr>
<td><code>0, 0</code></td>
<td>The default in which UI will be anchored at its center.</td>
</tr>
<tr>
<td><code>0.5, 0.5</code></td>
<td>UI will anchor at the bottom left.</td>
</tr>
<tr>
<td><code>0.5, -0.5</code></td>
<td>UI will anchor at the top left.</td>
</tr>
<tr>
<td><code>-0.5, 0.5</code></td>
<td>UI will anchor at the top right.</td>
</tr>
<tr>
<td><code>-0.5, -0.5</code></td>
<td>UI will anchor at the bottom right.</td>
</tr>
</tbody>
</table>

See also [StudsOffset](StudsOffset%20-%20property.md),
[StudsOffsetWorldSpace](StudsOffsetWorldSpace%20-%20property.md),
[ExtentsOffset](ExtentsOffset%20-%20property.md), and
[ExtentsOffsetWorldSpace](ExtentsOffsetWorldSpace%20-%20property.md) which
are offset properties that work in 3D space instead.

**Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BillboardGui#SizeOffset) · [Exact member record](../../../Records/Members/9603285f47e5b0222463.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
