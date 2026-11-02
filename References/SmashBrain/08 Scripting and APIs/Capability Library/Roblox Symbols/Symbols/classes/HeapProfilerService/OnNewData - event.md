---
title: HeapProfilerService.OnNewData — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HeapProfilerService/events/HeapProfilerService.OnNewData
owner: HeapProfilerService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HeapProfilerService.yaml
source_sha256: f0a20ac2ecc4402408fd4efc51b4dc16ef0639ce4a5a666650d965b91247c254
member_sha256: 1fe69bca795832c093534def65b0dd82720af961ed0e1b4effe2b4326ac92ca5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HeapProfilerService.OnNewData — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HeapProfilerService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#heapprofilerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HeapProfilerService.OnNewData(player: Player, jsonString: buffer, id: int, compressedLength: int, uncompressedLength: int)
```

Fires on the requesting machine with the compressed Luau heap profile
produced for an earlier request.

Delivers a Luau heap profile that was generated on a remote machine in
response to a [HeapProfilerService:ClientRequestDataAsync()](ClientRequestDataAsync%20-%20method.md) or
[HeapProfilerService:ServerRequestDataAsync()](ServerRequestDataAsync%20-%20method.md) call. The profile
JSON is zstd-compressed and carried in `jsonString`; the receiving service
decompresses it, matches it to the pending request by `id`, and resolves
the yielding call. The `compressedLength` and `uncompressedLength`
arguments report the buffer's size before and after decompression.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) the profile is being delivered to, or `nil` when
the data is replicated to the server.

**jsonString** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A buffer holding the zstd-compressed JSON heap profile.

**id** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The identifier of the request this data corresponds to.

**compressedLength** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The size, in bytes, of the compressed profile buffer.

**uncompressedLength** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The size, in bytes, of the heap profile JSON after decompression.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HeapProfilerService#OnNewData) · [Exact member record](../../../Records/Members/6f078307b2d3dd36ca4d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
