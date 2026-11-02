---
title: ColorSequenceKeypoint.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/ColorSequenceKeypoint/constructors/ColorSequenceKeypoint.new
owner: ColorSequenceKeypoint
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml
source_sha256: 22664fa7887b18fd68249f55c108b9b9f6aad3549047b357f08788ef67020116
member_sha256: d6f8f81576952c7741d52ec7bb235476cc2f2c9ae032644ac763fc016caa1f6d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ColorSequenceKeypoint.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ColorSequenceKeypoint.md) · [Owner symbol route](../../../Routes/Datatypes.md#colorsequencekeypoint) · [Symbol home](../../../INDEX.md)

### Declaration

```text
ColorSequenceKeypoint.new(time: number, color: Color3)
```

Returns a ColorSequenceKeypoint from the given time and color.

Returns a [ColorSequenceKeypoint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ColorSequenceKeypoint.md) with the given `time` and
`color`. The `time` parameter should be a number between 0 and 1, where 0
represents the beginning of the sequence and 1 represents the end. The
`color` parameter is a [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) whose components must each be
between 0 and 1.

### Parameters

**time** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The position of the keypoint along the sequence, a number between 0
and 1.

**color** — `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The color value at this keypoint.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/ColorSequenceKeypoint#new) · [Exact member record](../../../Records/Members/d287526b88d807aba56d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
