---
title: InsertService:GetUserSets — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InsertService/methods/InsertService:GetUserSets
owner: InsertService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InsertService.yaml
source_sha256: 4ca7ae2837769a8331a1f46bd9139470775fab88705a57c258e9c2fcdb1ded29
member_sha256: 48d7e119bab28fd5f87650ab2c63a322e8e7f7944986b61550bc6f7fbcc19568
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InsertService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InsertService:GetUserSets — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InsertService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#insertservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InsertService:GetUserSets(userId: User) -> Array
```

Returns an array of dictionaries, containing information about sets owned
by the user.

Returns an array of dictionaries, containing information about sets owned
by the user. This includes

- Sets the user is subscribed to.
- Sets that the user created.
- A single set containing the models created by the user.
- A single set containing the decals created by the user.

Note:

- All values in the dictionaries are
  <a href="../../../luau/strings.md">strings</a>, even if they are a
  number.

<table>
  <thead>
  <tr>
    <th>Name</th>
    <th>Description</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td>Name</td>
    <td>The name of the set.</td>
  </tr>
  <tr>
    <td>Description</td>
    <td>The description of the set.</td>
  </tr>
  <tr>
    <td>ImageAssetId</td>
    <td>An assetId for the icon of the set.</td>
  </tr>
  <tr>
    <td>CreatorName</td>
    <td>The creator of the set.</td>
  </tr>
  <tr>
    <td>AssetSetId</td>
    <td>The set's unique ID on the website.</td>
  </tr>
  <tr>
    <td>CategoryId</td>
    <td>Identical to AssetSetId</td>
  </tr>
  <tr>
    <td>SetType</td>
    <td>The type of set that this set is.</td>
  </tr>
  </tbody>
</table>

### Deprecation notice

[Sets have been removed](https://devforum.roblox.com/t/sunsetting-sets/189402)
from Roblox.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the user whose sets to retrieve.

### Returns

**Result 1** — `Array`

An array of dictionaries containing information about the user's sets.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InsertService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InsertService#GetUserSets) · [Exact member record](../../../Records/Members/a5d906af0e880df358c9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
