---
title: ModuleScript — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ModuleScript.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModuleScript.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ModuleScript

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ModuleScript.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A script type that runs once when `LuaGlobals.require()` is called with
it. Returns exactly one value, usually a table of functions, to used by other
scripts. Useful for compartmentalizing code.


A [ModuleScript](ModuleScript.md) is a script type that returns exactly one value by a
call to `LuaGlobals.require()`. [ModuleScripts](ModuleScript.md) run
once and only once per Luau environment and return the exact same value for
subsequent calls to `LuaGlobals.require()`.

[ModuleScripts](ModuleScript.md) are essential objects for adhering to the
"Don't Repeat Yourself" (DRY) principle, allowing you to write a function only
once and use it everywhere. Having multiple copies of a function is
problematic when you need to change their behavior, so you should define
functions or groups of functions in [ModuleScripts](ModuleScript.md) and
have your [Scripts](Script.md) and [LocalScripts](LocalScript.md) call
`LuaGlobals.require()` on those modules.

It's important to know that return values from
[ModuleScripts](ModuleScript.md) are independent with regards to
[Scripts](Script.md) and [LocalScripts](LocalScript.md), and other
environments like the
[Command&nbsp;Bar](../../../studio/ui-overview.md#command-bar). Using
`LuaGlobals.require()` on a [ModuleScript](ModuleScript.md) in a
[LocalScript](LocalScript.md) will run the code on the client, even if a [Script](Script.md)
did so already on the server. Therefore, be careful if you're using a
[ModuleScript](ModuleScript.md) on the client and server at the same time, or debugging
it within Studio.

Note that the first call to `LuaGlobals.require()` will not yield
(halt) unless the [ModuleScript](ModuleScript.md) yields (calls [task.wait()](../libraries/task.md) for
example), in which case the current thread that called
`LuaGlobals.require()` will yield until the [ModuleScript](ModuleScript.md)
returns a value. If a [ModuleScript](ModuleScript.md) is attempting to
`LuaGlobals.require()` another [ModuleScript](ModuleScript.md) that in turn tries
to `LuaGlobals.require()` it, the thread will **hang and never halt**
(cyclic `LuaGlobals.require()` calls do not generate errors). Be
mindful of your module dependencies in large projects!

If a [ModuleScript](ModuleScript.md) is uploaded to Roblox and the root module has the
name set to `MainModule`, it can be uploaded as a model and required using
`LuaGlobals.require()` with the model's asset ID. Then it can be loaded
into your experience, although this logic only works on the server and will
error on the client. If other users want to use the module, it must be public.


**Inherits:** [LuaSourceContainer](LuaSourceContainer.md)

**Memory Category:** Script

**Code Samples:** ["Simple-ModuleScript-Example", "Simple-ModuleScript-Usage"]

## Properties

### ModuleScript.LinkedSource

Used to store a URL that points to an online script source. Binds the
online code to the script's [Script.Source](Script.md).


Used to store a URL that points to an online script source. Binds the
online code to the script's [Script.Source](Script.md).


**Type:** ContentId

**Tags:** ["Deprecated"]

**Deprecation Message:** This property is now replaced by
[packages](../../../projects/assets/packages.md) which has greater
functionality.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LoadUnownedAsset"]

### ModuleScript.Source

The code to be executed.


The code to be executed.

If you want to read or modify a script that the user has open, consider
using the [ScriptEditorService](ScriptEditorService.md) to interact with the Script Editor
instead.


**Type:** ProtectedString

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["PluginOrOpenCloud"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#modulescript) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
