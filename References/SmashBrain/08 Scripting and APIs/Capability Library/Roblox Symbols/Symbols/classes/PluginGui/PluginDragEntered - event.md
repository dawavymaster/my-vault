---
title: PluginGui.PluginDragEntered — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginGui/events/PluginGui.PluginDragEntered
owner: PluginGui
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginGui.yaml
source_sha256: 815948b74a97079822edb1f6d386c60363a18913b6c39d8bdcbdc69e883cc9d3
member_sha256: e4194e34b366240619902f9137406e511a943390a168b259ede20d373b717c15
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginGui.PluginDragEntered — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugingui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
PluginGui.PluginDragEntered(dragData: Dictionary)
```

Fires when the user's mouse enters a PluginGui during a drag operation
started by [Plugin:StartDrag()](../Plugin/StartDrag%20-%20method.md).

**PluginDragEntered** fires when the user's mouse enters the
[PluginGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginGui.md) during a drag operation started by
[Plugin:StartDrag()](../Plugin/StartDrag%20-%20method.md).

This event is useful for displaying a "Drop Here" UI on PluginGuis where a
drag operation can be dropped. Such a UI should be hidden when either
[PluginDragLeft](PluginDragLeft%20-%20event.md) or
[PluginDragDropped](PluginDragDropped%20-%20event.md) fire.

See also:

- [PluginGui.PluginDragLeft](PluginDragLeft%20-%20event.md)
- [PluginGui.PluginDragMoved](PluginDragMoved%20-%20event.md)
- [PluginGui.PluginDragDropped](PluginDragDropped%20-%20event.md)

### Parameters

**dragData** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A copy of the data originally passed to [Plugin:StartDrag()](../Plugin/StartDrag%20-%20method.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "plugin-drag-and-drop"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginGui#PluginDragEntered) · [Exact member record](../../../Records/Members/b538ff44a3e2ecc6865f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
