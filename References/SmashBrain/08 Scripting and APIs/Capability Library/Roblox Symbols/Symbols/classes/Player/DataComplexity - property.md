---
title: Player.DataComplexity — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Player/properties/Player.DataComplexity
owner: Player
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Player.yaml
source_sha256: dae0d1a8e201b3469af11dc317e077b3e08a45245ac7ceb20b777d96c1e7e5f9
member_sha256: f5e26850dac003246c8a1e932428f7e8c159932877e2538a4672fbdd417065ee
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Player.DataComplexity — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#player) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Player.DataComplexity: int
```

The total amount of data currently being stored in the player's cache on
the current place.

This property was once used by an ancient data persistence method to
indicate the total amount of data currently being stored in the player's
cache on the current place.

#### Notes

- Booleans and numbers cost 1 data complexity unit.
- Strings cost their length divided by 100 in data complexity units.
- Instances cost their DataCost in data complexity units.
- Saving the default value (0 for numbers, false for booleans, "" for
  strings and `nil` for Instances) removes the key from the DataComplexity
  count.
- If, when using the SaveBoolean, SaveString, SaveNumber or SaveInstance
  functions, the DataComplexity for the player goes over the limit
  (currently 45000 units, defined by DataComplexityLimit), the function
  throws an error, the value is not saved, and any previous value of the
  key that was being saved to is deleted.

### Deprecation notice

This item is deprecated, as it may have been used for a now obsolete data
persistence method. Please save and load player data using
[DataStoreService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreService.md) for new work.

**Type:** `int`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "ReadOnly",
    "NotReplicated",
    "Deprecated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Players"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Player#DataComplexity) · [Exact member record](../../../Records/Members/766e5a3105cc8850d75c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
