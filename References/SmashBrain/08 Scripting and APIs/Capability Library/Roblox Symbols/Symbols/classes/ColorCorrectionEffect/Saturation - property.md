---
title: ColorCorrectionEffect.Saturation — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ColorCorrectionEffect/properties/ColorCorrectionEffect.Saturation
owner: ColorCorrectionEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml
source_sha256: 2f10ff99c7cde52a4d329d0f011be963a317710ff0ca2afd1d27e43ece9f77c1
member_sha256: 5f59b6d17e929ee0d494ccf9b4b5d3163fb5f1588a42c3fe80bae028597f28f8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ColorCorrectionEffect.Saturation — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ColorCorrectionEffect.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#colorcorrectioneffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PostEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PostEffect.md).

### Declaration

```text
ColorCorrectionEffect.Saturation: float
```

Determines the change in intensity of colors.

This property determines the change in intensity of pixel colors. Values
above `1` will cause colors to be more vivid while values below `0` will
make colors more dull, eventually reaching full desaturation at `-1`.

**Type:** `float`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ColorCorrectionEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect#Saturation) · [Exact member record](../../../Records/Members/8790b9a26afc8e9b4fef.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
