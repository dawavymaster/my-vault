---
title: HeapProfilerService:ServerRequestDataAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HeapProfilerService/methods/HeapProfilerService:ServerRequestDataAsync
owner: HeapProfilerService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HeapProfilerService.yaml
source_sha256: f0a20ac2ecc4402408fd4efc51b4dc16ef0639ce4a5a666650d965b91247c254
member_sha256: f8cf1a5b71803321341c35c323852a61a639633c4cbe25a7a2ed2d8f9e3975ab
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HeapProfilerService:ServerRequestDataAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HeapProfilerService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#heapprofilerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HeapProfilerService:ServerRequestDataAsync() -> string
```

Yields until the server's Luau heap profile is available, then returns it
as a JSON string.

Requests a Luau heap profile from the server. When called on the server,
the profile is generated locally and returned immediately. When called
from a client, a request is sent to the server and this function yields
until the compressed profile is replicated back through
[HeapProfilerService.OnNewData](OnNewData%20-%20event.md), decompressed, and returned. If the
server does not respond within 10 seconds, the request fails.

The returned string has the same JSON structure as
[HeapProfilerService:ClientRequestDataAsync()](ClientRequestDataAsync%20-%20method.md).

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

A JSON-encoded string containing the server's Luau heap profile.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HeapProfilerService#ServerRequestDataAsync) · [Exact member record](../../../Records/Members/1e24d866361838318d3b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
