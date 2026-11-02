---
title: math.frexp — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/math/functions/math.frexp
owner: math
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/math.yaml
source_sha256: c572ebb5479b204829bdbad0f3eb17f28c74ab0a8e47589fd8f22f52720dc9fb
member_sha256: 784bb75956281d798f523c8eb7970bc51218fb56f1f0a964daf3900b783b38f0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# math.frexp — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/math.md) · [Owner symbol route](../../../Routes/Libraries.md#math) · [Symbol home](../../../INDEX.md)

### Declaration

```text
math.frexp(x: number) -> number, int
```

Returns `m` and `e` such that `x` = `m`\*`2`^`e`.

Returns `m` and `e` such that `x` = `m`\*`2`^`e`. `e` is an integer and
the absolute value of `m` is in the range of `0.5` to `1` (inclusive of
`0.5` but exclusive of `1`), or zero when `x` is zero.

### Parameters

**x** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number to decompose into mantissa and exponent.

### Returns

**Result 1** — `number`

The mantissa `m`, a value whose absolute value is in `[0.5, 1)` or
zero.

**Result 2** — `int`

The exponent `e` such that `x = m * 2^e`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/math#frexp) · [Exact member record](../../../Records/Members/91f9ff40a1742f319c8d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
