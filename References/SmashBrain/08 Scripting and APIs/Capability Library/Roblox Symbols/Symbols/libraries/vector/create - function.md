---
title: vector.create — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/vector/functions/vector.create
owner: vector
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/vector.yaml
source_sha256: 283c2df8c017abb82dd77bac84261a9cebef9672f85314f97348c3660e221601
member_sha256: ddb5178e60be81eb67c732c3a022562fd097b8ad5661f9bbe28007fba008eada
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# vector.create — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md) · [Owner symbol route](../../../Routes/Libraries.md#vector) · [Symbol home](../../../INDEX.md)

### Declaration

```text
vector.create(x: number, y: number, z: number) -> vector
```

Creates a new vector with the given component values.

Creates a new vector with the given component values. The `z` parameter
defaults to `0` when omitted, so `vector.create(1, 2)` is equivalent to
`vector.create(1, 2, 0)`.

### Parameters

**x** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The x component of the new vector.

**y** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The y component of the new vector.

**z** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The z component of the new vector. Defaults to `0` when omitted.

### Returns

**Result 1** — `vector` — [vector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md)

A new vector with the specified x, y, and z component values.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/vector#create) · [Exact member record](../../../Records/Members/365dc0913db95253ed1e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
