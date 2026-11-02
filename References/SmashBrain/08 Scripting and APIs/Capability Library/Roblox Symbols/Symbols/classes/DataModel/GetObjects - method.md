---
title: DataModel:GetObjects — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataModel/methods/DataModel:GetObjects
owner: DataModel
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataModel.yaml
source_sha256: 6ccd3a610059f42a9384fddbb5fb2daa45fc687c813f83d168b5e0343d5503a5
member_sha256: f706ca8c5b3c35a81da439a5cfd491f835b735ea275de5cc9d00fbee6a9438dc
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataModel:GetObjects — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datamodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [ServiceProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md).

### Declaration

```text
DataModel:GetObjects(url: ContentId) -> Instances
```

Returns an array of [Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) associated with the given
content URL.

This method returns an array of [Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) associated with
the given content URL. It can be used to insert content from the Roblox
library. It's not possible to insert [Sounds](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) using this
method as they do not have an [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) associated with them and
have only a content URL.

Unlike [InsertService:LoadAsset()](../InsertService/LoadAsset%20-%20method.md), `DataModel:GetObjects()` does
not require an asset to be "trusted," meaning that an asset doesn't need
to be owned by the logged in user, or created by Roblox, to be inserted.
However, if the asset is not owned by the logged in user it must be freely
available.

Due to this function's security context it can only be used by plugins or
the command bar. For an alternative that can be used in
[Scripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) and [LocalScripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md), see
[InsertService:LoadAsset()](../InsertService/LoadAsset%20-%20method.md).

### Deprecation notice

This item is deprecated. Do not use it for new work.

### Parameters

**url** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The given content URL.

### Returns

**Result 1** — `Instances`

An array of [Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) associated with the content
URL.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "view-a-plugin-s-source-code",
  "batch-convert-decal-web-urls-to-image-content-ids"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataModel#GetObjects) · [Exact member record](../../../Records/Members/0bac56ab9f5658890025.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
