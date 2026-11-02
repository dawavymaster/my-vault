---
title: LocalizationService:GetTableEntries — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationService/methods/LocalizationService:GetTableEntries
owner: LocalizationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationService.yaml
source_sha256: 0a6345bbac7dce888699c811feb34741540be53b826de61a8ea23ed10b18bc49
member_sha256: 4fb84458e4c68366ee7f5ace9ac37e75efce9ba953275ba1ce4b7df871492db7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationService:GetTableEntries — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationService:GetTableEntries(instance: Instance = nil) -> Array
```

Gets all entries used for automated localization.

Returns an `Array`, where each element of the returned `Array` is itself
an `Array` of entries in the same format as described in
[LocalizationTable:GetEntries()](../LocalizationTable/GetEntries%20-%20method.md). The order of the elements in the
returned `Array` is the same order that the
[LocalizationTables](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) will be searched through to
attempt automated localization for the provided [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md). The
entry elements within a particular [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) are returned
in an unspecified order.

This function returns entries regardless of whether the object is a
[GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) with [GuiBase2d.AutoLocalize](../GuiBase2d/AutoLocalize%20-%20property.md) enabled. An object
that is a [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) will not actually be automatically localized
unless [GuiBase2d.AutoLocalize](../GuiBase2d/AutoLocalize%20-%20property.md) is enabled.

The ordering of the tables is as follows:

- First, it looks for the earliest [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md) ancestor of the
  object (including the provided object) that has a
  [GuiBase2d.RootLocalizationTable](../GuiBase2d/RootLocalizationTable%20-%20property.md). Tables then append in the same
  order as described in [GuiBase2d.RootLocalizationTable](../GuiBase2d/RootLocalizationTable%20-%20property.md) by going
  up through the [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) ancestors of that
  [GuiBase2d.RootLocalizationTable](../GuiBase2d/RootLocalizationTable%20-%20property.md). If no such
  [GuiBase2d.RootLocalizationTable](../GuiBase2d/RootLocalizationTable%20-%20property.md) is found, no tables append in
  this step. If `instance` is `nil`, no tables append in this step.
- Next, tables from the [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) hierarchy under
  [LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) append. For each child
  [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) of [LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md), it appends
  tables going up from the lowest descendant [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) of
  the tables parented to the service, all the way up to the children of
  the service. If there are no children of [LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md)
  that are [LocalizationTables](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md), then no tables
  append in this step.
- Finally, the cloud [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) appends to the array. If
  there is no cloud [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md), or the cloud
  [LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) has not yet loaded, then no table appends in
  this step.

This function does not yield. It will not wait until the cloud
[LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) has loaded.

### Parameters

**instance** — `Instance`

Default field: `"nil"`.

The [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) for which to retrieve the ordered localization
table entries. If nil, only entries from the
[LocalizationService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) hierarchy and the cloud
[LocalizationTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationTable.md) are returned.

### Returns

**Result 1** — `Array`

An array of arrays, where each array is in the same format as
described in [LocalizationTable:GetEntries()](../LocalizationTable/GetEntries%20-%20method.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationService#GetTableEntries) · [Exact member record](../../../Records/Members/867f5edc8d62cc1e2a13.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
