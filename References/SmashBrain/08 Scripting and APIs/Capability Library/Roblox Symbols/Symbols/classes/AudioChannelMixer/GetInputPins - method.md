---
title: AudioChannelMixer:GetInputPins — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioChannelMixer/methods/AudioChannelMixer:GetInputPins
owner: AudioChannelMixer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioChannelMixer.yaml
source_sha256: 57dbf0ab561868aef36d837626e5c2a99b8c09dbdc9955ace2f3b7f1b224ae7e
member_sha256: 1db034e551056e859bdff97b037e3a5cbd764c1443376c9ea2ec16235082b8cb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelMixer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioChannelMixer:GetInputPins — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioChannelMixer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiochannelmixer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioChannelMixer:GetInputPins() -> Array
```

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.TargetName](../Wire/TargetName%20-%20property.md)
to connect to this instance via its [Wire.TargetInstance](../Wire/TargetInstance%20-%20property.md) property.

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.TargetName](../Wire/TargetName%20-%20property.md)
to connect to this instance via its [Wire.TargetInstance](../Wire/TargetInstance%20-%20property.md) property.

For [AudioChannelMixer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioChannelMixer.md), these are:

- `"Input"`
- `"Left"`
- `"Right"`
- `"Center"`
- `"SurroundLeft"`
- `"SurroundRight"`
- `"BackLeft"`
- `"BackRight"`
- `"Sub"`
- `"TopLeft"`
- `"TopRight"`
- `"TopBackLeft"`
- `"TopBackRight"`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelMixer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioChannelMixer#GetInputPins) · [Exact member record](../../../Records/Members/5de31bf33d4f813fd4e9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
