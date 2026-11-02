---
title: AudioEmitter:GetOutputPins — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioEmitter/methods/AudioEmitter:GetOutputPins
owner: AudioEmitter
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioEmitter.yaml
source_sha256: 2acb50f8c17352436b2da58488ef4652200904c6df4dee68d3e01a2494e4db5c
member_sha256: f150c55faf61eb4726fc3b186cd213a1437a1d83e8174e86a573586d95a3188f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioEmitter:GetOutputPins — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioemitter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioEmitter:GetOutputPins() -> Array
```

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.SourceName](../Wire/SourceName%20-%20property.md)
to connect to this instance via its [Wire.SourceInstance](../Wire/SourceInstance%20-%20property.md) property.

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.SourceName](../Wire/SourceName%20-%20property.md)
to connect to this instance via its [Wire.SourceInstance](../Wire/SourceInstance%20-%20property.md) property.

For [AudioEmitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md), there are none.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of strings representing valid pin names.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEmitter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter#GetOutputPins) · [Exact member record](../../../Records/Members/689bb7dca7839307ff91.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
