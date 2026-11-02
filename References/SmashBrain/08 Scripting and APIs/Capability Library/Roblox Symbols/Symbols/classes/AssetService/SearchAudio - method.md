---
title: AssetService:SearchAudio — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AssetService/methods/AssetService:SearchAudio
owner: AssetService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AssetService.yaml
source_sha256: 44605093ec1bbabbb7eecf9ffe139040bf3e4a77011fd78fe989f16e2b93c2c1
member_sha256: 04f6224272a0052c38f748541b9ffbefb8223317272ac2209c0012db51aae771
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AssetService:SearchAudio — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#assetservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AssetService:SearchAudio(searchParameters: AudioSearchParams) -> AudioPages
```

Finds audio assets matching a variety of search criteria.

This deprecated method finds audio assets matching a variety of search
criteria. Use [SearchAudioAsync()](SearchAudioAsync%20-%20method.md)
instead.

### Deprecation notice

Use [SearchAudioAsync()](SearchAudioAsync%20-%20method.md) instead.

### Parameters

**searchParameters** — `AudioSearchParams` — [AudioSearchParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioSearchParams.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [AudioSearchParams](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioSearchParams.md) object defining the search criteria such
as keyword, title, artist, audio type, and duration range.

### Returns

**Result 1** — `AudioPages` — [AudioPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPages.md)

An [AudioPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioPages.md) object containing the paginated results of the
audio search.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AssetRead"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "printing-search-audio-result-titles"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AssetService#SearchAudio) · [Exact member record](../../../Records/Members/e07b91ae43d5f17f20a9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
