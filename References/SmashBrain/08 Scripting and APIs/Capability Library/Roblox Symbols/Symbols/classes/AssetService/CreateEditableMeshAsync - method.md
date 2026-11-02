---
title: AssetService:CreateEditableMeshAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AssetService/methods/AssetService:CreateEditableMeshAsync
owner: AssetService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AssetService.yaml
source_sha256: 44605093ec1bbabbb7eecf9ffe139040bf3e4a77011fd78fe989f16e2b93c2c1
member_sha256: 4eb1d5927c736d9c49ec4da3cd0ffd34361b98ab39c996ef341f389112e832fd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AssetService:CreateEditableMeshAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#assetservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AssetService:CreateEditableMeshAsync(content: Content, editableMeshOptions: Dictionary?) -> EditableMesh
```

Returns a new [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) object created from an existing mesh
content ID.

Returns a new [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) object created from an existing
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) or mesh [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) ID. By default, an
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) created from this method will be fixed size such that
mesh data can only be modified, not added nor removed. A fixed size
[EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) consumes less memory and should be preferred when
possible.

If the device-specific editable memory budget is exhausted, creation will
fail and this method will return `nil`.

See the **Enabling for Published Experiences** and **Permissions**
sections of [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) for special considerations when using
this API.

### Parameters

**content** — `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Reference to asset content stored externally or as an object within
the place, wrapping a single value of one of the supported
[ContentSourceType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContentSourceType.md) values.

**editableMeshOptions** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Options table containing controls for the method:

- `FixedSize` – A `bool`. Default value is `true`, and the returned
  [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) will not allow you to add or remove vertices,
  only modify their values. Set to `false` if the ability to change
  the mesh topology is required, at the expense of using more memory.

### Returns

**Result 1** — `EditableMesh` — [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md)

The new [EditableMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableMesh.md) object.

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
    "AssetRead"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AssetService#CreateEditableMeshAsync) · [Exact member record](../../../Records/Members/1fc26d54ca6203264be9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
