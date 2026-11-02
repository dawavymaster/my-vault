---
title: ColorSequenceKeypoint.Value — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/ColorSequenceKeypoint/properties/ColorSequenceKeypoint.Value
owner: ColorSequenceKeypoint
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml
source_sha256: 22664fa7887b18fd68249f55c108b9b9f6aad3549047b357f08788ef67020116
member_sha256: cea46bc445b213ef576ea46a01b55c6cc9a3ce12dd0d1d5bd045a5bfe988b25b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ColorSequenceKeypoint.Value — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ColorSequenceKeypoint.md) · [Owner symbol route](../../../Routes/Datatypes.md#colorsequencekeypoint) · [Symbol home](../../../INDEX.md)

### Declaration

```text
ColorSequenceKeypoint.Value: Color3
```

The Color3 value of the keypoint.

The [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) color value at this keypoint's position in the
sequence. When the engine evaluates a [ColorSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ColorSequence.md), it
linearly interpolates between adjacent keypoints' color values in RGB
color space based on time. Each component of the color (red, green, blue)
must be between 0 and 1. Defaults to (0, 0, 0) (black).

**Type:** `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ColorSequenceKeypoint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/ColorSequenceKeypoint#Value) · [Exact member record](../../../Records/Members/f8651d3bc91f14ff7207.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
