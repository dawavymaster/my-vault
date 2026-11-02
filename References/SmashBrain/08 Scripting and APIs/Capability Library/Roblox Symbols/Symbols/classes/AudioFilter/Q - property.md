---
title: AudioFilter.Q — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioFilter/properties/AudioFilter.Q
owner: AudioFilter
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioFilter.yaml
source_sha256: e4ce512846e961acfeef9df2d27b447a7366811f2b3cbd2873a25f7d4b3e19eb
member_sha256: 7ecc172e5b9bbbd931404816405dfa016e891ace4cc506ff77c3814ecc33196b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioFilter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioFilter.Q — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioFilter.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiofilter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioFilter.Q: float
```

For peaking, lowpass, highpass, bandpass, and notch filters, controls the
selectiveness or resonance.

The quality value used to determine the slope or resonance of the curve
represented by the filter. Only applies when the
[FilterType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioFilter.md) is `Peak`, `Lowpass[x]dB`, `Highpass[x]dB`,
`Bandpass`, or `Notch`. Ranges from 0.1 to 10.

For [FilterType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioFilter.md) values of
[Lowpass12dB](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioFilterType.md) and
[Highpass12dB](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AudioFilterType.md), a **Q** value of
`sqrt(2) / 2`, or `0.707`, corresponds to a flat filter at a 12dB/octave
slope.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioFilter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioFilter#Q) · [Exact member record](../../../Records/Members/87abd10d3adc8b00a24b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
