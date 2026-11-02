---
title: BaseScript.LinkedSource — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BaseScript/properties/BaseScript.LinkedSource
owner: BaseScript
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BaseScript.yaml
source_sha256: a719d42e0a848de8a7766aef52d1de3e1929abe10c96e87b822c06915e7af59a
member_sha256: 5b3c4fa9bef25b0a1a6bec34677f09c70200c961c4e318340eaea0dbf88bf76b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BaseScript.LinkedSource — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseScript.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basescript) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md).

### Declaration

```text
BaseScript.LinkedSource: ContentId
```

The content ID of an uploaded script. When set binds the uploaded code to
the script's [Script.Source](../Script/Source%20-%20property.md).

The content ID of an uploaded script. When set binds the uploaded code to
the script's [Script.Source](../Script/Source%20-%20property.md).

By default, this property is set to _'[Embedded]'_. This means the source
of the script is not linked to an upload script and is instead written in
the script.

```lua
script.LinkedSource = "http://www.roblox.com/asset/?id=1014476" -- link source
```

Developers should remove a linked source via the properties window, rather
than setting the property to _'[Embedded]'_.

For the LinkedSource property for [ModuleScripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ModuleScript.md),
please see [ModuleScript.LinkedSource](../ModuleScript/LinkedSource%20-%20property.md).

### Deprecation notice

This property is now replaced by
[packages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/packages.md) which has greater
functionality.

**Type:** `ContentId`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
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
  "capabilities": [
    "LoadUnownedAsset"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BaseScript#LinkedSource) · [Exact member record](../../../Records/Members/213eea74fd6988acf9dd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
