---
title: bit32.replace — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/bit32/functions/bit32.replace
owner: bit32
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/bit32.yaml
source_sha256: c8db8c7c6266b97e54147b8093ed4bf0903f3dc3dad18c958b5c9a98e5772b6a
member_sha256: 7219145c6a7424077a36b0f39c109f3fd97b41dc3308902c7a2795a03f260edf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# bit32.replace — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/bit32.md) · [Owner symbol route](../../../Routes/Libraries.md#bit32) · [Symbol home](../../../INDEX.md)

### Declaration

```text
bit32.replace(n: number, v: number, field: number, width: number = 1) -> number
```

Return a copy of a number with a range of bits replaced by a given value.

Returns a copy of `n` with the bits `field` to `field + width - 1`
replaced by the value `v`. See [bit32.extract()](extract%20-%20function.md) for details about
`field` and `width`.

### Parameters

**n** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number in which to replace bits.

**v** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The replacement value to insert into the bit range.

**field** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The zero-based position of the least significant bit to replace.

**width** — `number`

Default field: `1`.

The number of bits to replace.

### Returns

**Result 1** — `number`

A copy of `n` with the specified bit range replaced by `v`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/bit32#replace) · [Exact member record](../../../Records/Members/77969b990335e699cfd1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
