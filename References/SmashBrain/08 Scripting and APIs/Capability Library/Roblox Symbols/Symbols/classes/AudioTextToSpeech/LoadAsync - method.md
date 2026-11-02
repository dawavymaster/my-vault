---
title: AudioTextToSpeech:LoadAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioTextToSpeech/methods/AudioTextToSpeech:LoadAsync
owner: AudioTextToSpeech
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
source_sha256: 60bcb0d9c3ec3fc048d96b47318d410a9b668e27ca4d8d601714c2c63b6bd4f4
member_sha256: 945655a1729d07c319c9ddcc9b46b83d7f2b6868325f94436a67b455f6d98acf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioTextToSpeech:LoadAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioTextToSpeech.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiotexttospeech) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioTextToSpeech:LoadAsync() -> AssetFetchStatus
```

Generates speech audio.

A blocking call that begins the generation of speech audio based on the
current parameters. It will yield until the speech generation either
completes or fails. Status is returned by an AssetFetchStatus value.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `AssetFetchStatus` — [AssetFetchStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md)

An [AssetFetchStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md) — [Success](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md)
once the speech audio has been generated, or
[Failure](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetFetchStatus.md) if generation could not be
completed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioTextToSpeech#LoadAsync) · [Exact member record](../../../Records/Members/6084d6f5e5d0d9871c5d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
