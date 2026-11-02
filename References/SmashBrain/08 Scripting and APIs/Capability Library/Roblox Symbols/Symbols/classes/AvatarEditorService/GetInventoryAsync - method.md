---
title: AvatarEditorService:GetInventoryAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AvatarEditorService/methods/AvatarEditorService:GetInventoryAsync
owner: AvatarEditorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AvatarEditorService.yaml
source_sha256: 16c9a7d3db295aee1822953bee2d5d516a2cb42e7c6e65e697c0fdbd72913064
member_sha256: cf9d64513c47edbc58a2ce257675c4bb831a4ae27bc5a2799d702fb4072acc52
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AvatarEditorService:GetInventoryAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AvatarEditorService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#avatareditorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AvatarEditorService:GetInventoryAsync(assetTypes: Array) -> InventoryPages
```

Returns an [InventoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InventoryPages.md) object with information about owned
items in the users inventory with the given AvatarAssetTypes.

Returns an [InventoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InventoryPages.md) object with information about owned
items in the users inventory with the given
[AvatarAssetTypes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md).

The returned table includes the following fields:

```lua
[
    {
      "AssetId": 0,
      "AssetType": "string",
      "Created": "string",
      "Name": "string",
      "CreatedTime": DateTime,
      "ExpirationTime": DateTime,
    }
]
```

<table>
  <thead>
    <tr>
      <th>Field</th>
      <th>Type</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
  <tr>
    <td><code>AssetId</code></td>
    <td>number</td>
    <td>The asset ID.</td>
  </tr>
  <tr>
    <td><code>AssetType</code></td>
    <td>string</td>
    <td>The asset type as a string.</td>
  </tr>
  <tr>
    <td><code>Created</code></td>
    <td>string</td>
    <td>ISO 8601 timestamp of when the item was acquired.</td>
  </tr>
  <tr>
    <td><code>Name</code></td>
    <td>string</td>
    <td>The display name of the item.</td>
  </tr>
  <tr>
    <td><code>CreatedTime</code></td>
    <td>DateTime</td>
    <td>When the item was acquired, as a <code>Datatype.DateTime</code> value.</td>
  </tr>
  <tr>
    <td><code>ExpirationTime</code></td>
    <td>DateTime</td>
    <td>Optional. The absolute time when the item's timed ownership expires. Only present for items acquired via a timed option. Absent for permanently owned items.</td>
  </tr>
  </tbody>
</table>

### Parameters

**assetTypes** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [AvatarAssetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md) that can will be checked for in the
player's inventory.

### Returns

**Result 1** — `InventoryPages` — [InventoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InventoryPages.md)

An [InventoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InventoryPages.md) object containing information about owned
items matching the given asset types.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AvatarEditorService-GetInventoryAsync-TimedOptions"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AvatarEditorService#GetInventoryAsync) · [Exact member record](../../../Records/Members/260428e535dc78ef5a49.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
