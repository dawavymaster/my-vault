---
title: ScriptProfilerService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ScriptProfilerService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScriptProfilerService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that captures sampling-based profiles of Luau script execution on
the server or on a client.


`ScriptProfilerService` provides a scripting interface to Roblox's Luau script
profiler, which periodically samples running Luau threads to attribute CPU
time to the functions that consume it.

Profiling is controlled independently for the server and for individual
clients: [ServerStart()](ScriptProfilerService.md) and
[ServerStop()](ScriptProfilerService.md) govern server-side
scripts, while [ClientStart()](ScriptProfilerService.md) and
[ClientStop()](ScriptProfilerService.md) govern a given
player's client. Calling
[ServerRequestData()](ScriptProfilerService.md) or
[ClientRequestData()](ScriptProfilerService.md) collects
a snapshot of the profiling results, which is delivered asynchronously through
the [OnNewData](ScriptProfilerService.md) event as a JSON string.
That string can be turned into a structured Luau table with
[DeserializeJSON()](ScriptProfilerService.md).

This service powers the Script Profiler in the in-experience Developer
Console.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### ScriptProfilerService:ClientRequestData

Requests the current script profiling data from the specified player's
client.


Requests a snapshot of the profiling data collected for the given player's
client. The data is not returned directly; instead it is delivered
asynchronously through the
[OnNewData](ScriptProfilerService.md) event as a JSON string.

When called on the server this replicates a data request to the target
client, and when called on the client it gathers the local player's
profiling data directly. On a client the `player` argument must be the
local player.


**Parameters**

- player (`Player`): The [Player](Player.md) whose client should report its profiling data. When
called on a client, this must be the local player.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptProfilerService:ClientStart

Begins Luau script profiling for the specified player's client.


Begins profiling the Luau scripts running on the given player's client.
The profiler periodically samples running Luau threads at `frequency`
samples per second; if `frequency` is omitted it defaults to `1000`, and a
value outside the range `[1, 10000]` raises an error.

When called on the server this replicates a request to the target client
to start profiling, and when called on the client it starts sampling the
local player's scripts directly. On a client the `player` argument must be
the local player.


**Parameters**

- player (`Player`): The [Player](Player.md) whose client should start profiling. When called on
a client, this must be the local player.


- frequency (`int?`): Optional sampling frequency in samples per second. Defaults to `1000`
and must be within the range `[1, 10000]`.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptProfilerService:ClientStop

Stops Luau script profiling for the specified player's client.


Stops profiling the Luau scripts running on the given player's client.

When called on the server this replicates a request to the target client
to stop profiling, and when called on the client it stops sampling the
local player's scripts directly. On a client the `player` argument must be
the local player.


**Parameters**

- player (`Player`): The [Player](Player.md) whose client should stop profiling. When called on
a client, this must be the local player.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptProfilerService:DeserializeJSON

Parses a script-profiling JSON string into a structured Luau table.


Converts the raw JSON produced by the profiler into a Luau table so the
results can be inspected programmatically rather than parsed by hand. The
returned table mirrors the profiling session, exposing entries such as its
version, session start and end times, categories, call nodes, and function
metadata.

An empty or non-object input yields no data.


**Parameters**

- jsonString (`string?`): The profiling data encoded as a JSON string, such as the value
delivered by [OnNewData](ScriptProfilerService.md).


**Returns**

- result (`Dictionary`): A dictionary representing the parsed profiling data, including the
session's categories, call nodes, and function metadata.


**Tags:** ["CustomLuaState"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptProfilerService:ServerRequestData

Requests the current script profiling data from the server.


Requests a snapshot of the profiling data collected on the server. The
data is not returned directly; instead it is delivered asynchronously
through the [OnNewData](ScriptProfilerService.md) event as a
JSON string, with no associated player.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptProfilerService:ServerStart

Begins Luau script profiling on the server.


Begins profiling the Luau scripts running on the server. The profiler
periodically samples running Luau threads at `frequency` samples per
second; if `frequency` is omitted it defaults to `1000`, and a value
outside the range `[1, 10000]` raises an error.


**Parameters**

- frequency (`int?`): Optional sampling frequency in samples per second. Defaults to `1000`
and must be within the range `[1, 10000]`.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptProfilerService:ServerStop

Stops Luau script profiling on the server.


Stops profiling the Luau scripts running on the server.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### ScriptProfilerService.OnNewData

Fires when a new profiling data snapshot becomes available after a data
request.


Fires when a new profiling snapshot becomes available, in response to
[ClientRequestData()](ScriptProfilerService.md) or
[ServerRequestData()](ScriptProfilerService.md). The
data is delivered as a JSON string in `jsonString`; pass it to
[DeserializeJSON()](ScriptProfilerService.md) to
obtain a structured table. `player` identifies the client the data came
from, or is `nil` when the data was collected on the server.


**Parameters**

- player (`Player`): The [Player](Player.md) whose client produced the data, or `nil` for data
collected on the server.


- jsonString (`string`): The profiling data encoded as a JSON string.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#scriptprofilerservice) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
