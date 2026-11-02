---
title: AssetPatchSettings.ContentId — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AssetPatchSettings/properties/AssetPatchSettings.ContentId
owner: AssetPatchSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AssetPatchSettings.yaml
source_sha256: a5c2a90531154342bcf5e2113e33cc968d7f4f3ce62a0947917f04a5c61db357
member_sha256: 14adc9f789b965c523f0217fca2ae0cebe1152a1919ed3449ed81876ea11c717
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetPatchSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AssetPatchSettings.ContentId — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetPatchSettings.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#assetpatchsettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AssetPatchSettings.ContentId: string
```

The content ID used to override this patch asset when it is served by
[AssetDeliveryProxy](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetDeliveryProxy.md).

The content ID used to override this asset when it is served by
[AssetDeliveryProxy](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetDeliveryProxy.md), for example
`rbxasset://models/DataModelPatch/DataModelPatch.rbxm`. When
[IncrementalPatchBuilder](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IncrementalPatchBuilder.md) finishes a build, it registers the
serialized patch under this content ID so that requests for that asset
return the patched content. Defaults to an empty string.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetPatchSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AssetPatchSettings#ContentId) · [Exact member record](../../../Records/Members/677cef68901a76222563.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
