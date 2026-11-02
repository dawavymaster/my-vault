---
title: DataStoreListingPages.Cursor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataStoreListingPages/properties/DataStoreListingPages.Cursor
owner: DataStoreListingPages
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataStoreListingPages.yaml
source_sha256: f006d2da802e3d4dff206c5094ba5b43be582cfa668c738cbc8034146fab5a25
member_sha256: 5c7a3ad40be52248a764af79761233ed6779e1ade166f442dbb6e8909625fa28
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreListingPages.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataStoreListingPages.Cursor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreListingPages.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datastorelistingpages) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Pages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pages.md).

### Declaration

```text
DataStoreListingPages.Cursor: string
```

Marks the position from which the next page of data stores is retrieved.

A read-only pagination cursor that marks the position from which the next
page of data stores is retrieved. Defaults to an empty string.

When you call [Pages:AdvanceToNextPageAsync()](../Pages/AdvanceToNextPageAsync%20-%20method.md), a non-empty cursor
is sent as the exclusive start key so the request returns the data stores
that follow the current page; while it remains empty, the request fetches
the first page. The cursor is cleared once there are no more data stores
to return, at which point [Pages.IsFinished](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pages.md) becomes `true`.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": true
  },
  "capabilities": [
    "DataStore"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataStoreListingPages.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataStoreListingPages#Cursor) · [Exact member record](../../../Records/Members/fedb79a8af3a0696b444.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
