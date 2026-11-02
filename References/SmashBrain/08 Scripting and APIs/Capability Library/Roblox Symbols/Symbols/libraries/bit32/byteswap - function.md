---
title: bit32.byteswap — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/bit32/functions/bit32.byteswap
owner: bit32
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/bit32.yaml
source_sha256: c8db8c7c6266b97e54147b8093ed4bf0903f3dc3dad18c958b5c9a98e5772b6a
member_sha256: c365dbf782c5ac354e727e5026430c1f20fd6ae525e12c584add6a0ed1cd4b17
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# bit32.byteswap — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/bit32.md) · [Owner symbol route](../../../Routes/Libraries.md#bit32) · [Symbol home](../../../INDEX.md)

### Declaration

```text
bit32.byteswap(x: number) -> number
```

Returns the given number with the order of the bytes swapped.

Reverses the byte order of the 32-bit unsigned integer representation of
`x`. The four bytes are rearranged so that the most-significant byte
becomes the least-significant byte and vice versa, converting between
big-endian and little-endian representations.

```lua
print(bit32.byteswap(0xAABBCCDD)) --> 0xDDCCBBAA
print(bit32.byteswap(0x00000001)) --> 0x01000000
```

This is useful when reading or writing binary data that uses a different
byte order (endianness) than expected, such as network protocols or file
formats that store multi-byte integers in big-endian order.

### Parameters

**x** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number whose bytes to swap.

### Returns

**Result 1** — `number`

The number with its byte order reversed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/bit32#byteswap) · [Exact member record](../../../Records/Members/75aafeb2a389698247ca.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
