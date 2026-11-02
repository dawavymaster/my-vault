---
title: HeapProfilerService:ClientRequestDataAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HeapProfilerService/methods/HeapProfilerService:ClientRequestDataAsync
owner: HeapProfilerService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HeapProfilerService.yaml
source_sha256: f0a20ac2ecc4402408fd4efc51b4dc16ef0639ce4a5a666650d965b91247c254
member_sha256: 03f71b59b4f73723a4b38a3187afbe147219a7fe5c07f7650b5ca3e2cf11eece
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HeapProfilerService:ClientRequestDataAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HeapProfilerService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#heapprofilerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HeapProfilerService:ClientRequestDataAsync(player: Player) -> string
```

Yields until the Luau heap profile of the specified player's client is
available, then returns it as a JSON string.

Requests a Luau heap profile from the client belonging to `player`. When
called on that client itself, the profile is generated locally and
returned immediately. When called from the server, a request is sent to
the client and this function yields until the compressed profile is
replicated back through [HeapProfilerService.OnNewData](OnNewData%20-%20event.md),
decompressed, and returned. If the client does not respond within 10
seconds, the request fails.

The returned string is JSON containing a `Report` section (heap memory
broken down by value type, memory category, and userdata class, plus an
aggregated size graph) and a `Refs` section (unique and unparented
instance references).

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) whose client Luau heap should be profiled.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

A JSON-encoded string containing the client's Luau heap profile.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HeapProfilerService#ClientRequestDataAsync) · [Exact member record](../../../Records/Members/dd725c6b58f2b4246155.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
