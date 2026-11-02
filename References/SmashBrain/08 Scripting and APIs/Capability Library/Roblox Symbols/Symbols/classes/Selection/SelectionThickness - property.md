---
title: Selection.SelectionThickness — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Selection/properties/Selection.SelectionThickness
owner: Selection
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Selection.yaml
source_sha256: 87c1d63ea5c1a6f547fc2f5d6888c7f8095a4825fcf050e1a2ec3fd9f0ab4bf3
member_sha256: 9af95cc46ff5ddac118361eddd87de625c0c1b23ca5c3cc040e3dae2febfe37d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Selection.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Selection.SelectionThickness — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Selection.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#selection) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Selection.SelectionThickness: float
```

The thickness of the selection highlight outline drawn around selected
[Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) in Roblox Studio's viewport.

The thickness of the selection highlight outline drawn around selected
[Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) in Roblox Studio's viewport.

This read-only property returns the current outline thickness as a float.
The default value is `0.02`. The value is controlled by Roblox Studio and
cannot be changed through the scripting API.

This property can be read in [Plugins](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) to query the current
selection visualization setting, such as when drawing custom overlays that
need to match the built-in selection appearance.

**Type:** `float`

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
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Selection.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Selection#SelectionThickness) · [Exact member record](../../../Records/Members/35f7152e35b95df7f0ac.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
