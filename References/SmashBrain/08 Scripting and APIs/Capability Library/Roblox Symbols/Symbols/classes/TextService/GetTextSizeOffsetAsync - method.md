---
title: TextService:GetTextSizeOffsetAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextService/methods/TextService:GetTextSizeOffsetAsync
owner: TextService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextService.yaml
source_sha256: 776a7428b0fce361ca7cd9a1a9c575e4a2428e76dbccf7262c47354340802023
member_sha256: 65d787ab12d6607d28593b14df926ba049c13193527b3e88c61d39b1ae6e0a02
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextService:GetTextSizeOffsetAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextService:GetTextSizeOffsetAsync(fontSize: int, font: Datatype.Font) -> float
```

Returns the offset used to up-scale text based on the current
[GuiService.PreferredTextSize](../GuiService/PreferredTextSize%20-%20property.md) setting.

Returns the offset used to up-scale text based on
[GuiService.PreferredTextSize](../GuiService/PreferredTextSize%20-%20property.md), a property which may change through
the player's setting in the Roblox or in‑experience **Settings** menus.

This offset can be used as an additive value to adjust the core height
value of a [TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) or [TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) based on
[PreferredTextSize](../GuiService/PreferredTextSize%20-%20property.md).

Note that, currently, the `fontSize` and `font` parameters do not affect
the outcome and this method returns merely the offset as described above.
Also note that this method can fail because of network errors and should
be wrapped in [LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) to catch and handle errors.

### Parameters

**fontSize** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The font size, in offsets. This parameter currently does not affect
the returned offset.

**font** — `Datatype.Font`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The font. This parameter currently does not affect the returned
offset.

### Returns

**Result 1** — `float`

The offset, in pixels, to add to the height of a [TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) or
[TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) to up-scale it for the player's current
[PreferredTextSize](../GuiService/PreferredTextSize%20-%20property.md) setting.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "TextService-GetTextSizeOffsetAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextService#GetTextSizeOffsetAsync) · [Exact member record](../../../Records/Members/36a1abbe5e7775d029d9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
