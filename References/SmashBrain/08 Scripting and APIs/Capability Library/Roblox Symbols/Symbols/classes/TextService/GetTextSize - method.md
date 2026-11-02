---
title: TextService:GetTextSize — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextService/methods/TextService:GetTextSize
owner: TextService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextService.yaml
source_sha256: 776a7428b0fce361ca7cd9a1a9c575e4a2428e76dbccf7262c47354340802023
member_sha256: 78b21c292523a6a0fd02f290ea80021ee020d69956f135a4f48c81a4b8ca8b28
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextService:GetTextSize — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextService:GetTextSize(string: string, fontSize: int, font: Enum.Font, frameSize: Vector2) -> Vector2
```

Computes the [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) dimensions (in pixels) that will be taken
up with text when using the specified formatting parameters and size
constraints.

Computes the [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) dimensions (in pixels) that will be taken
up with text when using the specified formatting parameters and size
constraints.

This method is a useful alternative to the `TextBounds` property of the
[TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md)/[TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) objects, since `GetTextSize()` can
calculate the dimensions required by a particular text string in a
[TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) or [TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) before such an object is created
or text property set.

This method is limited to fonts under [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md). To access more fonts
under [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md), use
[GetTextBoundsAsync()](GetTextBoundsAsync%20-%20method.md) instead.

### Parameters

**string** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The string for which the text size is to be calculated.

**fontSize** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The integer representing the font size used. Does not accept an
[FontSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FontSize.md) value.

**font** — `Enum.Font` — [Enum](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Enum.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The font used.

**frameSize** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [GuiBase2d.AbsoluteSize](../GuiBase2d/AbsoluteSize%20-%20property.md) of the text object to be used.
Required to compute how the text will wrap.

### Returns

**Result 1** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

The size of the space required, in pixels, by the string with the
specified formatting.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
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
  "textservice-getting-the-text-size"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextService#GetTextSize) · [Exact member record](../../../Records/Members/95d16f68a2a4161b8083.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
