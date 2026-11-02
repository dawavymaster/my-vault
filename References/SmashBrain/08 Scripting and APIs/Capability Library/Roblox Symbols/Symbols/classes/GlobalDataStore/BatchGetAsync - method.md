---
title: GlobalDataStore:BatchGetAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GlobalDataStore/methods/GlobalDataStore:BatchGetAsync
owner: GlobalDataStore
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GlobalDataStore.yaml
source_sha256: 4f28b79752c064460478df8c3a8256b8da22dee605b78e8a0b697f95225cecf7
member_sha256: 3b2286caee6bf1009c8b2d588a9c2446b0655e445538ccbfb89298107ba22f9d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GlobalDataStore:BatchGetAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#globaldatastore) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GlobalDataStore:BatchGetAsync(keys: Array, options: Dictionary = nil) -> Dictionary
```

Returns the values of multiple keys from the data store in a single
request.

This function retrieves the values of multiple keys in a single request.

This method is currently only supported on [OrderedDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/OrderedDataStore.md).
Calling it on a standard [GlobalDataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalDataStore.md) or [DataStore](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStore.md) will
throw an error.

Unlike [GlobalDataStore:GetAsync()](GetAsync%20-%20method.md), this method does not return
[DataStoreKeyInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataStoreKeyInfo.md) since ordered data stores do not support
versioning or metadata.

The returned dictionary maps each key to a table with a `value` field. For
example, if you request keys `{"coins", "gems"}`, the result might look
like:

```lua
{
    coins = { value = 100 },
    gems = { value = 50 }
}
```

Keys that do not exist in the data store or have empty values are omitted
from the result rather than returning nil values.

#### Limits

The `keys` array must contain at least one key and no more than the
server-configured maximum (default 100). Exceeding the limit will throw an
error. Each call counts against the ordered data store read budget based
on the number of keys requested.

### Parameters

**keys** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of key name strings to retrieve. The maximum number of keys
per request is determined by a server-side limit (default 100).

**options** — `Dictionary`

Default field: `"nil"`.

**(Optional)** Unused; has no effect.

### Returns

**Result 1** — `Dictionary`

A dictionary mapping each requested key (string) to a table containing
a `value` field with the key's current value. Keys that don't exist or
have no value are omitted from the result.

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
    "DataStore"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GlobalDataStore-BatchGetAsync1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalDataStore.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore#BatchGetAsync) · [Exact member record](../../../Records/Members/dad37849460ef6108ba9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
