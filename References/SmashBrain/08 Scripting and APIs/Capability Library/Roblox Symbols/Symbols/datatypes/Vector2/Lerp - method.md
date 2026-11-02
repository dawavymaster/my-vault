---
title: Vector2:Lerp — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Vector2/methods/Vector2:Lerp
owner: Vector2
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Vector2.yaml
source_sha256: 978d6231da7ec1f0a27e61f700d25b29d1d2bda6d21ec133ee200006c95bb00e
member_sha256: 1620a75458acaa61daf0dc52d544ff69af703e05520719c7f0fd2a1b8e4a6fa2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Vector2:Lerp — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) · [Owner symbol route](../../../Routes/Datatypes.md#vector2) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Vector2:Lerp(v: Vector2, alpha: number) -> Vector2
```

Returns a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) linearly interpolated between this
[Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) and the given goal by the given alpha.

Returns a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) linearly interpolated between this
[Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) and the given goal `v` by the fraction `alpha`, using
the formula `self + (v - self) * alpha`. An `alpha` of 0 returns `self`,
an `alpha` of 1 returns `v`, and values between 0 and 1 return a point in
between. Note that `alpha` is **not** clamped to `[0, 1]` — values outside
that range extrapolate beyond the two endpoints.

```lua
local a = Vector2.new(0, 0)
local b = Vector2.new(4, 8)
print(a:Lerp(b, 0.5))  --> 2, 4
```

### Parameters

**v** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The goal vector to interpolate toward.

**alpha** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The interpolation fraction, where 0 returns this vector and 1 returns
`v`.

### Returns

**Result 1** — `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Vector2.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Vector2#Lerp) · [Exact member record](../../../Records/Members/9866d7baa5e8a17d5827.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
