---
title: NumberSequenceKeypoint.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/NumberSequenceKeypoint/constructors/NumberSequenceKeypoint.new
owner: NumberSequenceKeypoint
namespace: datatypes
kind: constructors
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml
source_sha256: 0b4792ea564079bbfd9694e7d2d21bcc08c5538130cdcb587a4cf5d67b305137
member_sha256: 937ccfce365cd85f475ec2c5d0b50eb135c8e246d1e493d09f39fc76b7386bf7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NumberSequenceKeypoint.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequenceKeypoint.md) · [Owner symbol route](../../../Routes/Datatypes.md#numbersequencekeypoint) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
NumberSequenceKeypoint.new(time: number, value: number)
```

Returns a keypoint with the specified time and value.

Returns a [NumberSequenceKeypoint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequenceKeypoint.md) with the given `time` and
`value`, with [Envelope](Envelope%20-%20property.md)
defaulting to 0 (no random variance). The `time` parameter should be a
number between 0 and 1, and `value` can be any number.

### Parameters

**time** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The relative time position of the keypoint within the sequence,
expressed as a number from 0 to 1.

**value** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The base numeric value at this keypoint's time position.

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
NumberSequenceKeypoint.new(time: number, value: number, envelope: number)
```

Returns a keypoint with the specified time, value, and envelope.

Returns a [NumberSequenceKeypoint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequenceKeypoint.md) with the given `time`,
`value`, and `envelope`. The `envelope` parameter must be a non-negative
number that defines the amount of random variance applied to `value` at
runtime; the actual output for this keypoint is chosen randomly within
[value&nbsp;&minus;&nbsp;envelope,&nbsp;value&nbsp;+&nbsp;envelope].

### Parameters

**time** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The relative time position of the keypoint within the sequence,
expressed as a number from 0 to 1.

**value** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The base numeric value at this keypoint's time position.

**envelope** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The amount of random variance that can be applied to the value at
runtime; must be non-negative.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/NumberSequenceKeypoint#new) · [Exact member record](../../../Records/Members/b56793c27abae73eaaa8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
