---
title: HeapProfilerService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HeapProfilerService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HeapProfilerService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HeapProfilerService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Generates and retrieves Luau heap memory profiles from the client and server
Luau virtual machines for memory debugging.


`HeapProfilerService` captures snapshots of the Luau heap so that
memory-profiling tools can analyze script memory usage. Requesting a profile
runs a full garbage-collection cycle and then walks the heap of the target
Luau virtual machine, producing a JSON report that breaks memory down by value
type, memory category, and userdata class, together with an aggregated
ownership graph and a list of unique and unparented instance references.

Profiles can be requested for either the server or a specific client.
[HeapProfilerService:ServerRequestDataAsync()](HeapProfilerService.md) returns the server's
profile and [HeapProfilerService:ClientRequestDataAsync()](HeapProfilerService.md) returns a
given player's client profile. When the profiled machine differs from the
caller, the data is generated remotely, compressed, and replicated back
through the [HeapProfilerService.OnNewData](HeapProfilerService.md) event before the yielding
call resolves.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### HeapProfilerService:ClientRequestDataAsync

Yields until the Luau heap profile of the specified player's client is
available, then returns it as a JSON string.


Requests a Luau heap profile from the client belonging to `player`. When
called on that client itself, the profile is generated locally and
returned immediately. When called from the server, a request is sent to
the client and this function yields until the compressed profile is
replicated back through [HeapProfilerService.OnNewData](HeapProfilerService.md),
decompressed, and returned. If the client does not respond within 10
seconds, the request fails.

The returned string is JSON containing a `Report` section (heap memory
broken down by value type, memory category, and userdata class, plus an
aggregated size graph) and a `Refs` section (unique and unparented
instance references).


**Parameters**

- player (`Player`): The [Player](Player.md) whose client Luau heap should be profiled.


**Returns**

- result (`string`): A JSON-encoded string containing the client's Luau heap profile.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### HeapProfilerService:ServerRequestDataAsync

Yields until the server's Luau heap profile is available, then returns it
as a JSON string.


Requests a Luau heap profile from the server. When called on the server,
the profile is generated locally and returned immediately. When called
from a client, a request is sent to the server and this function yields
until the compressed profile is replicated back through
[HeapProfilerService.OnNewData](HeapProfilerService.md), decompressed, and returned. If the
server does not respond within 10 seconds, the request fails.

The returned string has the same JSON structure as
[HeapProfilerService:ClientRequestDataAsync()](HeapProfilerService.md).


**Returns**

- result (`string`): A JSON-encoded string containing the server's Luau heap profile.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### HeapProfilerService.OnNewData

Fires on the requesting machine with the compressed Luau heap profile
produced for an earlier request.


Delivers a Luau heap profile that was generated on a remote machine in
response to a [HeapProfilerService:ClientRequestDataAsync()](HeapProfilerService.md) or
[HeapProfilerService:ServerRequestDataAsync()](HeapProfilerService.md) call. The profile
JSON is zstd-compressed and carried in `jsonString`; the receiving service
decompresses it, matches it to the pending request by `id`, and resolves
the yielding call. The `compressedLength` and `uncompressedLength`
arguments report the buffer's size before and after decompression.


**Parameters**

- player (`Player`): The [Player](Player.md) the profile is being delivered to, or `nil` when
the data is replicated to the server.


- jsonString (`buffer`): A buffer holding the zstd-compressed JSON heap profile.


- id (`int`): The identifier of the request this data corresponds to.


- compressedLength (`int`): The size, in bytes, of the compressed profile buffer.


- uncompressedLength (`int`): The size, in bytes, of the heap profile JSON after decompression.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#heapprofilerservice) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
