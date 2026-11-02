---
title: math.lerp — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/math/functions/math.lerp
owner: math
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/math.yaml
source_sha256: c572ebb5479b204829bdbad0f3eb17f28c74ab0a8e47589fd8f22f52720dc9fb
member_sha256: 5045ddb88982ba796ca91bd8abdb20a731c9ae789403b091011edeadc0a78dce
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# math.lerp — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/math.md) · [Owner symbol route](../../../Routes/Libraries.md#math) · [Symbol home](../../../INDEX.md)

### Declaration

```text
math.lerp(a: number, b: number, t: number) -> number
```

Returns the linear interpolation between `a` and `b`.

Returns the linear interpolation between `a` and `b` based on the factor
`t`.

This function uses the formula `a`+`(b-a)`\*`t`. `t` is typically between
`0` and `1` but values outside this range are acceptable.

### Parameters

**a** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The starting value.

**b** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ending value.

**t** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The interpolation factor, typically between `0` and `1`.

### Returns

**Result 1** — `number`

The interpolated value between `a` and `b`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/math.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/math#lerp) · [Exact member record](../../../Records/Members/cbc8c8eb75ba14c61a91.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
