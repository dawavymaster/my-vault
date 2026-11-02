---
title: VideoSampler:GetSamplesAtTimesAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoSampler/methods/VideoSampler:GetSamplesAtTimesAsync
owner: VideoSampler
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoSampler.yaml
source_sha256: 552bff26c67b9b6ea16afdb0613a7462d6ddd71155068cb31c04cb67a37f5573
member_sha256: c8398e9e9b03fff802783bb89873545c9aaf88a5ab9ec794b9f3ac75416fc866
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoSampler.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoSampler:GetSamplesAtTimesAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoSampler.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videosampler) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
VideoSampler:GetSamplesAtTimesAsync(times: Array) -> List<VideoSample>
```

Gets image frames at the specified timestamps.

This method allows you to get a set of image frames from a video at
specified timestamps as image [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) objects.

### Parameters

**times** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of requested timestamps in seconds for which to retrieve
image frames. Each timestamp should be a number between `0` and
[TimeLength](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoSampler.md).

### Returns

**Result 1** — `List<VideoSample>`

An array of dictionary or nil values for each requested timestamp. If
a requested timestamp is out of range or the [VideoSampler](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoSampler.md) was
unable to produce a sample, the corresponding entry in the returned
array will be nil.

Each dictionary contains the following keys:

- `Time` (number): The timestamp of the returned image frame in
  seconds. This value may differ slightly from the requested
  timestamp.
- `Image` ([Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)): A [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) with a
  [SourceType](../../datatypes/Content/SourceType%20-%20property.md) of
  [ContentSourceType.Opaque](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ContentSourceType.md) containing the image frame at the
  corresponding timestamp.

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoSampler.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoSampler#GetSamplesAtTimesAsync) · [Exact member record](../../../Records/Members/452c494675fb05177210.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
