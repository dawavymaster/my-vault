---
title: AudioAnalyzer:GetSpectrum — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioAnalyzer/methods/AudioAnalyzer:GetSpectrum
owner: AudioAnalyzer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioAnalyzer.yaml
source_sha256: 4caeadb809a5a83dd5a54d8860378521d5fcdf8d2822f71854a3e9a774aa9915
member_sha256: 4b9a96b7481ad09a389fdf96599ff3da3a2754cd486b960b7075c88ce771a82c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioAnalyzer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioAnalyzer:GetSpectrum — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioAnalyzer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioanalyzer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioAnalyzer:GetSpectrum() -> Array
```

Returns the frequency spectrum of the last audio buffer.

Returns the frequency spectrum of the last audio buffer, as an array of
numbers. The elements of the array are root-mean-square volume levels,
evenly spaced from 0 hertz to 24,000 hertz. If any of the analyzer's
inputs come from an [AudioDeviceInput](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioDeviceInput.md), or this method is used from
a server script, it returns an empty array.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

A table of numbers representing the amplitude levels of various
frequencies of audio within the last buffer, or an empty table if a
spectrum cannot be obtained.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioAnalyzer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioAnalyzer#GetSpectrum) · [Exact member record](../../../Records/Members/6b03c7595cf466b2d538.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
