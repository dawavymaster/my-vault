---
title: AudioEmitter:GetDistanceAttenuation — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioEmitter/methods/AudioEmitter:GetDistanceAttenuation
owner: AudioEmitter
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioEmitter.yaml
source_sha256: 2acb50f8c17352436b2da58488ef4652200904c6df4dee68d3e01a2494e4db5c
member_sha256: ad684e281970a4c265163cadb97af46dcc0cd4fa51a9bbee6b2b873ccad67268
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioEmitter:GetDistanceAttenuation — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioemitter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioEmitter:GetDistanceAttenuation() -> Dictionary
```

Gets the distance attenuation curve that the [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) is
using, or an empty table if it's using the default curve.

Returns a table mapping distance to volume. Keys are numbers greater than
or equal to 0, while values are numbers between 0 and 1 (inclusive)
describing how volume attenuates over distance. This method returns an
empty table if the default distance attenuation curve is being used.

Note that this method always returns the custom curve set by
[SetDistanceAttenuation()](SetDistanceAttenuation%20-%20method.md),
regardless of the current
[DistanceAttenuationMode](DistanceAttenuationMode%20-%20property.md)
setting. When a preset mode is active, the custom curve is not used for
attenuation and this return value may not reflect the active rolloff
behavior.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Dictionary`

A table mapping distance to volume, as described above.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter#GetDistanceAttenuation) · [Exact member record](../../../Records/Members/476640b224e2516acf55.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
