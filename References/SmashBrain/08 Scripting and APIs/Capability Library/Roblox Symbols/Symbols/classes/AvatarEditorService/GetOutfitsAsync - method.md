---
title: AvatarEditorService:GetOutfitsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AvatarEditorService/methods/AvatarEditorService:GetOutfitsAsync
owner: AvatarEditorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AvatarEditorService.yaml
source_sha256: 16c9a7d3db295aee1822953bee2d5d516a2cb42e7c6e65e697c0fdbd72913064
member_sha256: fbc28739aa45032f4d71baec27d3e0628fe00ae1481e4a578e27b4f2e7bdc22b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AvatarEditorService:GetOutfitsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AvatarEditorService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#avatareditorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AvatarEditorService:GetOutfitsAsync(outfitSource: OutfitSource = All, outfitType: OutfitType = All) -> OutfitPages
```

Returns outfit data for the [Players.LocalPlayer](../Players/LocalPlayer%20-%20property.md).

This function returns outfit data for the [Players.LocalPlayer](../Players/LocalPlayer%20-%20property.md).
This would be used with
[Players:GetHumanoidDescriptionFromOutfitIdAsync()](../Players/GetHumanoidDescriptionFromOutfitIdAsync%20-%20method.md) to update the
players character to the outfit. Access to this would also depend on
[AvatarEditorService:PromptAllowInventoryReadAccess()](PromptAllowInventoryReadAccess%20-%20method.md) being
accepted by the user.

The returned table includes the following fields:

```lua
[
    {
      "Id": 0,
      "Name": "string",
      "IsEditable": true
    }
]
```

<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>type</th>
	<th>Description</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>id</td>
            <td>int</td>
            <td></td>
        </tr>
        <tr>
            <td>name</td>
            <td>string</td>
            <td></td>
        </tr>
        <tr>
            <td>isEditable</td>
            <td>boolean</td>
            <td></td>
        </tr>
    </tbody>
</table>

### Parameters

**outfitSource** — `OutfitSource` — [OutfitSource](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/OutfitSource.md)

Default field: `"All"`.

An [OutfitSource](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/OutfitSource.md) filter specifying which outfits to include.
Defaults to [OutfitSource.All](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/OutfitSource.md).

**outfitType** — `OutfitType` — [OutfitType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/OutfitType.md)

Default field: `"All"`.

An [OutfitType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/OutfitType.md) filter specifying the type of outfits to return.
Defaults to [OutfitType.All](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/OutfitType.md).

### Returns

**Result 1** — `OutfitPages` — [OutfitPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OutfitPages.md)

An [OutfitPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OutfitPages.md) object containing the outfit data for the local
player.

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
    "Players",
    "AssetRead"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AvatarEditorService#GetOutfitsAsync) · [Exact member record](../../../Records/Members/b3a416fba462ece55786.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
