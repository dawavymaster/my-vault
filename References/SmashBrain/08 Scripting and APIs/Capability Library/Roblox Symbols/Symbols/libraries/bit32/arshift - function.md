---
title: bit32.arshift — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/bit32/functions/bit32.arshift
owner: bit32
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/bit32.yaml
source_sha256: c8db8c7c6266b97e54147b8093ed4bf0903f3dc3dad18c958b5c9a98e5772b6a
member_sha256: 340ebe6608f7e1ad3dda8deb1c4e1a6415c678a6146a56d281e6d9a723ba5d4c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# bit32.arshift — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/bit32.md) · [Owner symbol route](../../../Routes/Libraries.md#bit32) · [Symbol home](../../../INDEX.md)

### Declaration

```text
bit32.arshift(x: number, disp: number) -> number
```

Returns a number after its bits have been arithmetically shifted to the
right by a given displacement.

Returns the number `x` shifted `disp` bits to the right. The number `disp`
may be any representable integer. Negative displacements shift to the
left.

This shift operation is what is called arithmetic shift. Vacant bits on
the left are filled with copies of the higher bit of `x`; vacant bits on
the right are filled with zeros. In particular, displacements with
absolute values higher than 31 result in zero or 0xFFFFFFFF (all original
bits are shifted out).

### Parameters

**x** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number whose bits shall be shifted.

**disp** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The integer number of bits to shift by.

### Returns

**Result 1** — `number`

The result of arithmetically shifting `x` by `disp` bits to the right.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/bit32.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/bit32#arshift) · [Exact member record](../../../Records/Members/c2ea594b7339b6342be1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
