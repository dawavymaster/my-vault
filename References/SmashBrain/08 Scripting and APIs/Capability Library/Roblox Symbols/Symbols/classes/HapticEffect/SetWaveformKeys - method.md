---
title: HapticEffect:SetWaveformKeys — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HapticEffect/methods/HapticEffect:SetWaveformKeys
owner: HapticEffect
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HapticEffect.yaml
source_sha256: 938baca025f000b5b40206030055f1fc8a512496d9b63a8a9406f4a8a65d009c
member_sha256: db9c703f088073f3787ab6f1b5a10da6319470acd97574acd2d1bcb9e117d12f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HapticEffect:SetWaveformKeys — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HapticEffect.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#hapticeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HapticEffect:SetWaveformKeys(keys: Array) -> ()
```

Defines a custom waveform as a table and applies it to the haptic.

    This method takes in an array of [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) objects.

This method lets you define a custom waveform as a table and apply it to
the haptic. It takes an array of [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) objects, each
constructed with three arguments: **time** in milliseconds, **value**
ranging from `0` (no haptic) to `1` (full intensity), and an
[KeyInterpolationMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md) that controls how the curve interpolates.
between keys.

### Parameters

**keys** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) objects defining the custom
haptic waveform, where each key specifies a time in milliseconds, an
intensity value from 0 (no haptic) to 1 (full intensity), and an
[KeyInterpolationMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyInterpolationMode.md) for interpolation between keys.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Input"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "HapticEffect-SetWaveformKeys"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HapticEffect#SetWaveformKeys) · [Exact member record](../../../Records/Members/6d16efc76da17b5f5908.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
