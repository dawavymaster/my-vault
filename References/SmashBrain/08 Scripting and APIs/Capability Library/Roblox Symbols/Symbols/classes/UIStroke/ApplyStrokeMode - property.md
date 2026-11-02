---
title: UIStroke.ApplyStrokeMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIStroke/properties/UIStroke.ApplyStrokeMode
owner: UIStroke
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIStroke.yaml
source_sha256: d005a1fe415e053d991d27e1034f4a31f9fe0f703434ba1c6bab775019c2856f
member_sha256: a25a46ca2d4c6cd04c197d23d494a00d9ebb0af6ab4e216d64db8f8668f9494f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIStroke.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIStroke.ApplyStrokeMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIStroke.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uistroke) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIStroke.ApplyStrokeMode: ApplyStrokeMode
```

Determines whether to apply the stroke to the object's border instead of
the text itself.

When a [UIStroke](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIStroke.md) instance is applied to a text object, this
property determines whether to apply the stroke to the object's border
instead of the text itself.




[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-As-Text-Outline.png)


<code>ApplyStrokeMode</code> = <code>Enum.ApplyStrokeMode.Contextual|Contextual</code>






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/UIStroke-Stroke-Mode-Border.png)


<code>ApplyStrokeMode</code> = <code>Enum.ApplyStrokeMode.Border|Border</code>

**Type:** `ApplyStrokeMode` — [ApplyStrokeMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ApplyStrokeMode.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIStroke.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIStroke#ApplyStrokeMode) · [Exact member record](../../../Records/Members/92fb8c7cc3fd376e5162.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
