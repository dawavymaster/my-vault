---
title: UniqueIdLookupService:GetOrCreateUniqueIdRemoteCommand — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UniqueIdLookupService/methods/UniqueIdLookupService:GetOrCreateUniqueIdRemoteCommand
owner: UniqueIdLookupService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UniqueIdLookupService.yaml
source_sha256: 30e7f04ff1955807470235e622d1cbcd4b457b0353a1bdab9c63378048b9e4bd
member_sha256: 452467b9eeeaa35b1b9fd1f39c906c1a43a0c0e8c08f1ed479e9cbf63bbb9ded
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniqueIdLookupService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UniqueIdLookupService:GetOrCreateUniqueIdRemoteCommand — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UniqueIdLookupService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uniqueidlookupservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
UniqueIdLookupService:GetOrCreateUniqueIdRemoteCommand(instance: Instance) -> string
```

Returns the RFC-4122 string form of the instance's
[UniqueId](../Instance/UniqueId%20-%20property.md), creating one if the instance does not
already have it.

Returns the RFC-4122 string representation of the given [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md)'s
[UniqueId](../Instance/UniqueId%20-%20property.md). If the instance does not yet have one,
a [UniqueId](../Instance/UniqueId%20-%20property.md) is generated for it (and for any
descendants that lack one) before the string is returned.

### Parameters

**instance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The instance whose [UniqueId](../Instance/UniqueId%20-%20property.md) to read or
create.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The instance's [UniqueId](../Instance/UniqueId%20-%20property.md) as an RFC-4122
string.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Unknown"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UniqueIdLookupService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UniqueIdLookupService#GetOrCreateUniqueIdRemoteCommand) · [Exact member record](../../../Records/Members/053acbdb74facea45864.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
