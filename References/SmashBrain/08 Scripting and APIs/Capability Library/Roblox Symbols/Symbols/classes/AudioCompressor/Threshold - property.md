---
title: AudioCompressor.Threshold — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioCompressor/properties/AudioCompressor.Threshold
owner: AudioCompressor
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioCompressor.yaml
source_sha256: 2d66d2af0428248a7b79e1880667769532ddc40d1a27153b7ec4fe8a4bbd1645
member_sha256: d4494295588b3e4956c15761aae97b08f8473b0a76d9fcbf17a22b075555518a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioCompressor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioCompressor.Threshold — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioCompressor.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiocompressor) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioCompressor.Threshold: float
```

Gain value at which the compressor will start to modify the input stream.

Gain value at which the compressor will start to modify the input stream,
in decibels, with a range of -60 to 0. When the input stream's volume
surpasses [Threshold](Threshold%20-%20property.md), the compressor will
take [Attack](Attack%20-%20property.md) seconds to kick in. When the
input stream's volume recedes below
[Threshold](Threshold%20-%20property.md), the compressor will take
[Release](Release%20-%20property.md) seconds to stop acting.

If any [Wires](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) are connected to the **Sidechain** pin of the
compressor, this threshold analyzes those streams instead of the **Input**
streams; this can be used to duck the volume of one stream in response to
another.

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
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioCompressor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioCompressor#Threshold) · [Exact member record](../../../Records/Members/81326f50bbf65d7c8e79.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
