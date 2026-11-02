---
title: DataModel:SetUniverseId — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataModel/methods/DataModel:SetUniverseId
owner: DataModel
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataModel.yaml
source_sha256: 6ccd3a610059f42a9384fddbb5fb2daa45fc687c813f83d168b5e0343d5503a5
member_sha256: 921f64938ae224a88609ca500bf917fd4d524f8cae2b55e349fdaf7b96a803f3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataModel:SetUniverseId — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datamodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [ServiceProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md).

### Declaration

```text
DataModel:SetUniverseId(universeId: int64) -> ()
```

Sets the [DataModel.GameId](GameId%20-%20property.md) of the current game instance to the
given `universeId`.

This function sets the [DataModel.GameId](GameId%20-%20property.md) of the current game
instance to the given `universeId`. This is useful when testing local
.rbxl files that have not been published to Roblox.

To access the [DataStoreService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreService.md) in an unpublished place, both
[DataModel:SetUniverseId()](SetUniverseId%20-%20method.md) and [DataModel:SetPlaceId()](SetPlaceId%20-%20method.md) must
be set.

### Parameters

**universeId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID to set the [DataModel.GameId](GameId%20-%20property.md) to.

### Returns

**Result 1** — `()`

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataModel#SetUniverseId) · [Exact member record](../../../Records/Members/89f907363a691fbcd1d5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
