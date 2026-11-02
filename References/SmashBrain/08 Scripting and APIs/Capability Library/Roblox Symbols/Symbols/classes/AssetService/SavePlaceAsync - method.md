---
title: AssetService:SavePlaceAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AssetService/methods/AssetService:SavePlaceAsync
owner: AssetService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AssetService.yaml
source_sha256: 44605093ec1bbabbb7eecf9ffe139040bf3e4a77011fd78fe989f16e2b93c2c1
member_sha256: d8982e097be72679ecfd2dad7e1dd99ccc073ddcbf509bed084b7be9424155a2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AssetService:SavePlaceAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#assetservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AssetService:SavePlaceAsync(requestParameters: Dictionary?) -> ()
```

Saves the state of the current place.

Saves the current state of the place. Keep in mind the following
guidelines and restrictions:

- This method only works for places that are created with
  [AssetService:CreatePlaceAsync()](CreatePlaceAsync%20-%20method.md) or that have the API enabled
  through the place's settings.
- This method overwrites the previous state of the place. To revert a
  save, publish an older version of the place.
- There are cases when saves can occur simultaneously in Studio and in
  multiple experience servers. The order of the saves happen in the order
  they are called.
- An active Team Create session in Studio blocks all saves from occurring.

### Parameters

**requestParameters** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional dictionary that includes `SaveWithoutPublish`, a boolean
indicating whether to save with publish or without publish, and
`PlaceId`, the destination place ID to save over. An example usage
would be: AssetService:SavePlaceAsync({PlaceId = 1, SaveWithoutPublish
= true}). If PlaceId is not provided, the default behavior will save
over the current original place which is calling SavePlaceAsync. If
SaveWithoutPublish is not provided, the default behavior is
SaveWithoutPublish=false.

### Returns

**Result 1** — `()`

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
    "AssetCreateUpdate"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AssetService#SavePlaceAsync) · [Exact member record](../../../Records/Members/0dc960d655fb3086f326.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
