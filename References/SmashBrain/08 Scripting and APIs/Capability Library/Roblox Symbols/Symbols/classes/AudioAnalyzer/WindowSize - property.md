---
title: AudioAnalyzer.WindowSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioAnalyzer/properties/AudioAnalyzer.WindowSize
owner: AudioAnalyzer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioAnalyzer.yaml
source_sha256: 4caeadb809a5a83dd5a54d8860378521d5fcdf8d2822f71854a3e9a774aa9915
member_sha256: f31b055a641cc62fe26e89ad0eb0311689c5a92f44b275f90249869bdf517b26
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioAnalyzer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioAnalyzer.WindowSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioAnalyzer.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioanalyzer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioAnalyzer.WindowSize: AudioWindowSize
```

Controls the resolution and timeliness of
[GetSpectrum](GetSpectrum%20-%20method.md).

Controls the size of arrays returned by
[GetSpectrum()](GetSpectrum%20-%20method.md). Larger windows contain
more data (so more-accurate frequency responses) but change less often.

**Type:** `AudioWindowSize` — [AudioWindowSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioWindowSize.md)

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
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioAnalyzer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioAnalyzer#WindowSize) · [Exact member record](../../../Records/Members/591d2882eb4c1421d35d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
