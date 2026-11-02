---
title: Random:NextNumber — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Random/methods/Random:NextNumber
owner: Random
namespace: datatypes
kind: methods
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Random.yaml
source_sha256: b8f9f398f7f721e2c9c3a8e79fd40b0e79c0f052fedd09cb9b063be2770c87a0
member_sha256: 01fcca266a7749dcb617c1475ea11202af450bc92060441646a0c49c3c7057e6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Random.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Random:NextNumber — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Random.md) · [Owner symbol route](../../../Routes/Datatypes.md#random) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
Random:NextNumber() -> number
```

Returns a pseudorandom number uniformly distributed over `[0, 1]`.

Returns a uniform pseudorandom real number in the range of 0 to 1,
inclusive.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `number`

A pseudorandom number uniformly distributed over [0, 1].

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 2

### Declaration

```text
Random:NextNumber(min: number, max: number) -> number
```

Returns a pseudorandom number uniformly distributed over `[min, max]`.

Returns a uniform pseudorandom real number in the range of `min` to `max`,
inclusive.

### Parameters

**min** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The minimum value of the range (inclusive).

**max** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The maximum value of the range (inclusive).

### Returns

**Result 1** — `number`

A pseudorandom number uniformly distributed over [min, max].

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Random.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Random#NextNumber) · [Exact member record](../../../Records/Members/f442b9d336cef0db2d2f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
