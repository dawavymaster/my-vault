---
title: TextService:GetFamilyInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextService/methods/TextService:GetFamilyInfoAsync
owner: TextService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextService.yaml
source_sha256: 776a7428b0fce361ca7cd9a1a9c575e4a2428e76dbccf7262c47354340802023
member_sha256: d24c062da31ee3a129f51c138f557e449f01dc02c1db5f3ac4c64f5403065086
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextService:GetFamilyInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextService:GetFamilyInfoAsync(assetId: ContentId) -> Dictionary
```

Returns a table containing the name and faces of a font family.

Returns a table containing the name and faces of a font family. If the
font family has already been loaded by a previous call to
`GetFamilyInfoAsync()`, [ContentProvider:PreloadAsync()](../ContentProvider/PreloadAsync%20-%20method.md), or a text
object with the [TextLabel.FontFace](../TextLabel/FontFace%20-%20property.md) property set, then the method
returns without yielding.

This method can fail because of network errors and should be wrapped in
[LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) to catch and handle errors.

### Parameters

**assetId** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Asset ID of the font family to look up.

### Returns

**Result 1** — `Dictionary`

The information about the font family.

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
  "TextService-GetFamilyInfoAsync-1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextService#GetFamilyInfoAsync) · [Exact member record](../../../Records/Members/e5b4a21240556c0b9712.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
