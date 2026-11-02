---
title: NumberSequenceKeypoint.Value — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/NumberSequenceKeypoint/properties/NumberSequenceKeypoint.Value
owner: NumberSequenceKeypoint
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml
source_sha256: 0b4792ea564079bbfd9694e7d2d21bcc08c5538130cdcb587a4cf5d67b305137
member_sha256: 44c9662b93ffc068cca0b0b1a084f36a3d3460611d9a5207323433332d88c56f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NumberSequenceKeypoint.Value — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequenceKeypoint.md) · [Owner symbol route](../../../Routes/Datatypes.md#numbersequencekeypoint) · [Symbol home](../../../INDEX.md)

### Declaration

```text
NumberSequenceKeypoint.Value: number
```

The base value of the keypoint.

The base numeric value at this keypoint's position in the sequence. When
the engine evaluates a [NumberSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/NumberSequence.md), it linearly interpolates
between adjacent keypoints' values based on time. If
[Envelope](Envelope%20-%20property.md) is greater than 0, the
actual output at runtime may vary randomly within the range
[Value&nbsp;&minus;&nbsp;Envelope,&nbsp;Value&nbsp;+&nbsp;Envelope].
Defaults to 0.

**Type:** `number`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": null,
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/NumberSequenceKeypoint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/NumberSequenceKeypoint#Value) · [Exact member record](../../../Records/Members/4b0d5068dfdc9808f05e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
