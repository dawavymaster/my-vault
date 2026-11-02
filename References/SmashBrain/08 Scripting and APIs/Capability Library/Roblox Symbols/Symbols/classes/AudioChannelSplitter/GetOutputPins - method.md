---
title: AudioChannelSplitter:GetOutputPins — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioChannelSplitter/methods/AudioChannelSplitter:GetOutputPins
owner: AudioChannelSplitter
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioChannelSplitter.yaml
source_sha256: 15d464b9a87b32638fbd7200360fb59e02e358ddfaf47c683edafebb8c2a5cf0
member_sha256: 4f94ad35ddb3a8e148840bd759cd21472f64db03cfbe9d494c32eeaef2af8995
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelSplitter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioChannelSplitter:GetOutputPins — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioChannelSplitter.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiochannelsplitter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioChannelSplitter:GetOutputPins() -> Array
```

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.SourceName](../Wire/SourceName%20-%20property.md)
to connect to this instance via its [Wire.SourceInstance](../Wire/SourceInstance%20-%20property.md) property.

Gets the list of pins that [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) can use in [Wire.SourceName](../Wire/SourceName%20-%20property.md)
to connect to this instance via its [Wire.SourceInstance](../Wire/SourceInstance%20-%20property.md) property.

For [AudioChannelSplitter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioChannelSplitter.md), these are:

- `"Output"`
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelSplitter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioChannelSplitter#GetOutputPins) · [Exact member record](../../../Records/Members/d7073427f7df8934f665.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
