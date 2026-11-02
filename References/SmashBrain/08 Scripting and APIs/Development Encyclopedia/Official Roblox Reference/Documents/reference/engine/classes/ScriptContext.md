---
title: ScriptContext — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ScriptContext.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScriptContext

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that manages the execution of all [BaseScript](BaseScript.md) objects.


This service controls all [BaseScript](BaseScript.md) objects. Most of the properties
and methods of this service are locked for internal use.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### ScriptContext:EnableCoverage

Marks an instance and its descendant scripts for code-coverage tracking.
Requires `PluginOrOpenCloud` security.


Requires `PluginOrOpenCloud` security; not callable from game scripts.
Registers `instance` as a coverage root so the engine records per-line and
per-function execution coverage for `instance` and every script descended
from it. Retrieve the recorded data with
[ScriptContext:GetCoverageStats()](ScriptContext.md).


**Parameters**

- instance (`Instance`): The instance to track; coverage is recorded for this instance and
every script descended from it.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["PluginOrOpenCloud"]

### ScriptContext:GetCoverageStats

Returns code-coverage statistics for scripts marked by
[EnableCoverage()](ScriptContext.md). Requires
`PluginOrOpenCloud` security.


Requires `PluginOrOpenCloud` security; not callable from experience
scripts. Returns an array of coverage results, one entry per tracked
script. Each entry is a table with a `Script` field (the script
[Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md%29) and a `GetHits()` function. Calling `GetHits()` returns
two arrays: per-line hit counts, where `-1` marks a line that was never
executed or was excluded, and per-function records containing each
function's `Name`, `Line`, and `Hits`.

Like [ScriptContext:EnableCoverage()](ScriptContext.md), this method raises an error
if coverage collection is not enabled.


**Returns**

- result (`Array`): An array of per-script coverage tables, each with a `Script` field and
a `GetHits` function for retrieving line and function hit counts.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["PluginOrOpenCloud"]

### ScriptContext:SetTimeout

Limits how long a script is allowed to run without yielding.


Sets the watchdog time limit that the engine applies to running scripts.
The value becomes the per-resumption execution budget: if a thread runs
for longer than `seconds` since it was last resumed without yielding, the
watchdog aborts it with the runtime error
`Script timeout: exhausted allowed execution time`.

The timeout defaults to `0`, which disables the watchdog so that scripts
may run without any time limit. Call this method with a positive value to
enable enforcement, or pass `0` to turn it back off.


**Parameters**

- seconds (`double`): The maximum time, in seconds, that a script may run between yields
before the watchdog interrupts it. A value of `0` disables the
timeout.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### ScriptContext.Error

Fired when an error occurs.


Fires when an unhandled error occurs while running a script, reporting the
error to any listening code. The engine raises this event from its
error-reporting path when a thread terminates with an error, passing the
error `message`, a formatted `stackTrace` string, and the `script` that
was running.

This event does not fire for errors raised by the watchdog when a script
exceeds its execution-time limit (see [ScriptContext:SetTimeout()](https://create.roblox.com/docs/reference/engine/classes/ScriptContext.md%29).


**Code Samples:** ["ScriptContext-Error1"]

**Parameters**

- message (`string`): The error message describing what went wrong.


- stackTrace (`string`): The call stack at the point the error occurred, formatted as a string.


- script (`Instance`): The script in which the error occurred.


**Security:** None

**Capabilities:** ["Logging"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#scriptcontext) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
