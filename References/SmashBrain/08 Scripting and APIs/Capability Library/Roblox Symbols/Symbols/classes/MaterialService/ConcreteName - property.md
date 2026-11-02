---
title: MaterialService.ConcreteName — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MaterialService/properties/MaterialService.ConcreteName
owner: MaterialService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MaterialService.yaml
source_sha256: d289690641bfa5b4bd06985f2dd3a8b9ef533bd45973b09c8b332698a43db9fe
member_sha256: e481413c62784481b27f8266c6f16e4eea5d3d9e5338f348f12e0ca6bc084f20
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MaterialService.ConcreteName — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#materialservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MaterialService.ConcreteName: string
```

Specify [MaterialVariant](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialVariant.md) name to override built-in Concrete.

Specify [MaterialVariant](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialVariant.md) name to override built-in Concrete. The
Specified MaterialVariant must have [MaterialVariant.BaseMaterial](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialVariant.md)
set to Concrete. This property is not scriptable; use
[MaterialService:GetBaseMaterialOverride()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialService.md) and
[MaterialService:SetBaseMaterialOverride()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialService.md) to access it from
scripts.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotScriptable"
  ],
  "security": {
    "read": "RobloxEngineSecurity",
    "write": "RobloxEngineSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Material Overrides",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Material"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MaterialService#ConcreteName) · [Exact member record](../../../Records/Members/6ab44309d6b260a8f015.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
