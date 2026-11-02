---
title: bit32.extract — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/bit32/functions/bit32.extract
owner: bit32
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/bit32.yaml
source_sha256: c8db8c7c6266b97e54147b8093ed4bf0903f3dc3dad18c958b5c9a98e5772b6a
member_sha256: bab81b05cf4208c661fd88f9f4fbdda4fbf49720309b1e62d924c91a77ee7b88
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# bit32.extract — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/bit32.md) · [Owner symbol route](../../../Routes/Libraries.md#bit32) · [Symbol home](../../../INDEX.md)

### Declaration

```text
bit32.extract(n: number, field: number, width: number = 1) -> number
```

Extract a range of bits from a number and return them as an unsigned
number.

Returns the unsigned number formed by the bits `field` to
`field + width - 1` from `n`. Bits are numbered from 0 (least significant)
to 31 (most significant). All accessed bits must be in the range [0, 31].
The default for `width` is 1.

### Parameters

**n** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number to extract bits from.

**field** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The zero-based position of the least significant bit to extract.

**width** — `number`

Default field: `1`.

The number of bits to extract.

### Returns

**Result 1** — `number`

The unsigned number formed by the extracted bit range.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/bit32#extract) · [Exact member record](../../../Records/Members/8a3375ca113eac312584.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
