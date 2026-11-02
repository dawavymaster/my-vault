---
title: Highlight.DepthMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Highlight/properties/Highlight.DepthMode
owner: Highlight
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Highlight.yaml
source_sha256: f97a847a1b1b7fd00eb04efe486dd4a44b2649ab512862fa98f186c29a63461c
member_sha256: fb11dbc2a3a2046ce9e63deb9311fec30d9a8e77c916ada49d815e0c81af0e57
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Highlight.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Highlight.DepthMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Highlight.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#highlight) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Highlight.DepthMode: HighlightDepthMode
```

Controls how the [Highlight](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Highlight.md) effect displays with respect to other
objects in the world.

Controls how the [Highlight](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Highlight.md) effect displays with respect to other
objects in the world. You can set this property to one of the following
options:

- [AlwaysOnTop](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HighlightDepthMode.md) — Allows the highlight
  to display regardless if there are objects between the camera and the
  highlighted object. This means the viewer is always able to see the
  highlight regardless of what is between the highlighted object and the
  camera.

- [Occluded](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HighlightDepthMode.md) — Hides the highlight if
  there are objects between the camera and the highlighted object. This
  means the viewer is only able to see the object if there are no
  obstructing objects between the highlighted object and the camera's
  view.

<table size="small">
<tbody>
  <tr>
    <td width="50%">
      

      
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-AlwaysOnTop.jpg)

      
DepthMode = AlwaysOnTop

      

    </td>
    <td width="50%">
      

      
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/highlighting-objects/DepthMode-Occluded.jpg)

      
DepthMode = Occluded

      

    </td>
  </tr>
</tbody>
</table>

**Type:** `HighlightDepthMode` — [HighlightDepthMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HighlightDepthMode.md)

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
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Highlight.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Highlight#DepthMode) · [Exact member record](../../../Records/Members/148a7ab4476d729d602e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
