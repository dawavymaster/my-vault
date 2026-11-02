---
title: AudioGate:GetOutputPins — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioGate/methods/AudioGate:GetOutputPins
owner: AudioGate
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioGate.yaml
source_sha256: de134fe68892c6023e58bc6d856ede1db2106b39e8c435347a7b97de1c5d330d
member_sha256: 94dbd2ec2971e98d7c5934adf0e3e26d4e67a86ffc2ace65324c202f747f0afb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioGate.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioGate:GetOutputPins — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioGate.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiogate) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioGate:GetOutputPins() -> Array
```

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.SourceName](../Wire/SourceName%20-%20property.md)
to connect to this instance via its [Wire.SourceInstance](../Wire/SourceInstance%20-%20property.md) property.

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.SourceName](../Wire/SourceName%20-%20property.md)
to connect to this instance via its [Wire.SourceInstance](../Wire/SourceInstance%20-%20property.md) property.

For [AudioGate](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioGate.md), this is `Output` only.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioGate.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioGate#GetOutputPins) · [Exact member record](../../../Records/Members/134d3889564b064aae0d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
