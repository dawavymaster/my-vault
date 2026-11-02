---
title: NumberRange.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/NumberRange/constructors/NumberRange.new
owner: NumberRange
namespace: datatypes
kind: constructors
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/NumberRange.yaml
source_sha256: c0e7c307185b7ca467e2613984b86d9e42d66de8be348ae98916b31f41781b87
member_sha256: 6d4df4795e6fa8bcbd0f1aa182ad09dad85813ede008df7c19e1d367e97dad65
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberRange.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NumberRange.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberRange.md) · [Owner symbol route](../../../Routes/Datatypes.md#numberrange) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
NumberRange.new(value: number)
```

Returns a new [NumberRange](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberRange.md) with the minimum and maximum set to
the `value`.

### Parameters

**value** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The number that both the minimum and maximum of the range are set to.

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
NumberRange.new(minimum: number, maximum: number)
```

Returns a new [NumberRange](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberRange.md) with the provided `minimum` and
`maximum`.

Returns a new [NumberRange](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberRange.md) with the provided `minimum` and
`maximum`. The `minimum` must be less than or equal to `maximum`.

### Parameters

**minimum** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The lower bound of the range.

**maximum** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The upper bound of the range.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberRange.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/NumberRange#new) · [Exact member record](../../../Records/Members/36267852db01c55dd5a7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
