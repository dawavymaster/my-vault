---
title: SoundService:GetMixerTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SoundService/methods/SoundService:GetMixerTime
owner: SoundService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SoundService.yaml
source_sha256: 74139a1816b5901b0b2482b67e809a08c60563e474d579a6a4c6116f1d586355
member_sha256: 7dca3c350557125a37c535291a79b853a573aa8e973210059ad6fce9cef76487
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SoundService:GetMixerTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#soundservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SoundService:GetMixerTime() -> double
```

Returns a number in seconds which increases as the audio engine mixes.

Returns a number in seconds that increases as the audio engine produces
output. Because this clock is derived from the number of audio samples the
mixer has processed, it is stable, sample-accurate, and monotonically
increasing, which makes it suitable for scheduling audible changes at
precise moments.

Use this value as the basis for the `atTime` argument of methods that
support scheduling playback to begin or end at an exact point in the
future, such as [Play()](../AudioPlayer/Play%20-%20method.md) and
[Stop()](../AudioPlayer/Stop%20-%20method.md). Those methods expect times derived from
[GetMixerTime()](GetMixerTime%20-%20method.md).

Note, [GetMixerTime()](GetMixerTime%20-%20method.md) starts at an
arbitrary value, and can differ between machines. It is not suitable for
synchronizing audio across sessions or networks.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `double`

A number in seconds. This value is stable, sample-accurate, and
monotonically-increasing. It's intended to be used for scheduling
audible changes at precise times.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SoundService#GetMixerTime) · [Exact member record](../../../Records/Members/1066bb95619e7fa4ba83.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
