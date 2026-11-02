---
title: ColorCorrectionEffect.TintColor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ColorCorrectionEffect/properties/ColorCorrectionEffect.TintColor
owner: ColorCorrectionEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml
source_sha256: 2f10ff99c7cde52a4d329d0f011be963a317710ff0ca2afd1d27e43ece9f77c1
member_sha256: 47d86a628397ed954edb1c679edd9138dd0653b7b9248c59540cf9de254eb24a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ColorCorrectionEffect.TintColor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ColorCorrectionEffect.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#colorcorrectioneffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PostEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PostEffect.md).

### Declaration

```text
ColorCorrectionEffect.TintColor: Color3
```

Determines by how much the RGB channels of pixels are scaled.

This property determines by what factors the RGB channels of pixel colors
are scaled. The effect is multiplicative, so changing this to 
`[255, 0, 0]`
 (red) would cause the green and blue
channels to be multiplied by `0`.

**Type:** `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "State",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect#TintColor) · [Exact member record](../../../Records/Members/3a5c005c1a847625f1b8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
