---
title: UIStroke.Thickness — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIStroke/properties/UIStroke.Thickness
owner: UIStroke
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIStroke.yaml
source_sha256: d005a1fe415e053d991d27e1034f4a31f9fe0f703434ba1c6bab775019c2856f
member_sha256: 4782e982f4297b6c51e3e6b437b1d51d5987dff7b155c2841204d6d3439a461a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIStroke.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIStroke.Thickness — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIStroke.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uistroke) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIStroke.Thickness: float
```

Determines the stroke's thickness.

This property determines the stroke's thickness, measured in pixels
(default) or scaled relative to the parent, depending on
[StrokeSizingMode](StrokeSizingMode%20-%20property.md).




[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Thickness-4.png)


<code>Thickness</code> = <code>4</code>






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Thickness-12.png)


<code>Thickness</code> = <code>12</code>




Be mindful of [tweening](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/animation.md) this [UIStroke](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIStroke.md)
property when applied to text objects. This renders and stores many glyph
sizes each frame, potentially causing performance issues or text
flickering.

**Type:** `float`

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
  "category": "Appearance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIStroke.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIStroke#Thickness) · [Exact member record](../../../Records/Members/8feecf2874295006c2ea.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
