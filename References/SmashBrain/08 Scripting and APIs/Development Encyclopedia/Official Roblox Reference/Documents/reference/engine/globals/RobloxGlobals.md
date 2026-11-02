---
title: Roblox globals — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-global
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/globals/RobloxGlobals.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Roblox globals

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/RobloxGlobals.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Built-in functions and constants unique to Roblox.


Roblox provides several unique built-in functions and variables in its
embedding of Luau. These are only found on Roblox and are not packaged by
default with Luau or Lua.


## Properties

### Enum

Contains all Enum objects.


A reference to the Enums data type, which stores all of the available
enums that can be used on Roblox.


**Type:** Enums

### game

Refers to the DataModel singleton, the root instance of a place's
hierarchy.


A reference to the [DataModel](../classes/DataModel.md), which is the root Instance of
Roblox's parent/child hierarchy.


**Type:** DataModel

### plugin

Refers to a Plugin singleton when the code is run in the context of a
Studio plugin.


A reference to the [Plugin](../classes/Plugin.md) object that represents the plugin being
run from this [Script](../classes/Script.md). This reference exists only in the context
where a script is executed as a plugin and is not passed to
[ModuleScripts](../classes/ModuleScript.md) within the plugin. To use this
reference in a [ModuleScript](../classes/ModuleScript.md), you must explicitly pass it.


**Type:** Plugin

**Code Samples:** ["RobloxGlobals-plugin"]

### shared

A table shared between all code running at the same execution context
level.


A table that is shared across all scripts that share the same execution
context level. This serves the exact same purpose as `_G`.


**Type:** Array

### script

A reference to the LuaSourceContainer object (Script, LocalScript, or
ModuleScript) that is executing this code.


A reference to the script object that is executing the code you are
writing. It can be either a [Script](../classes/Script.md), a [LocalScript](../classes/LocalScript.md), or a
[ModuleScript](../classes/ModuleScript.md). This variable is not available when executing code
from Roblox Studio's command bar.


**Type:** LuaSourceContainer

### workspace

A reference to the Workspace service, which contains all of the physical
components of a place.


A reference to the [Workspace](../classes/Workspace.md) service, which contains all of the
physical components of a Roblox world.


**Type:** Workspace

## Functions

### delay

Schedules a function to be called on the next Heartbeat after the given
duration (in seconds) has passed, with throttling.


Schedules a function to be executed after `delayTime` seconds have passed,
without yielding the current thread. This function allows multiple Luau
threads to be executed in parallel from the same stack. The delay will
have a minimum duration of 29 milliseconds, but this minimum may be higher
depending on the target framerate and various throttling conditions. If
the `delayTime` parameter is not specified, the minimum duration will be
used.


**Parameters**

- delayTime (`number`): The amount of time that this function will be queued before being
executed.


- callback (`function`): The function that will be executed once `delayTime` seconds have
passed.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been superseded by `Library.task.delay()` and should not
be used for future work.


### DebuggerManager

Refers to the legacy `DebuggerManager` class which acts as an interface
for the Luau debugger feature.


Returns the legacy `DebuggerManager` class which acts as an interface for
Roblox's Luau debugger feature.

This function is not recognized by Luau's analysis tool and will raise an
undefined global warning.


**Returns**

- result (`DebuggerManager`): The DebuggerManager singleton instance.


**Tags:** ["Deprecated"]

**Deprecation Message:** The `DebuggerManager` is obsolete and serves little to no use case for
developers.


### elapsedTime

Returns the amount of time in seconds that the current instance of Roblox
has been running for.


Returns how much time has elapsed since the current instance of Roblox was
started. In Roblox Studio, this begins counting up from the moment Roblox
Studio starts running, not just when opening a place.


**Returns**

- result (`number`): The elapsed time, in seconds, since the current Roblox instance
started running.


**Tags:** ["Deprecated"]

### PluginManager

Refers to the [PluginManager](../classes/PluginManager.md), a deprecated singleton that was
previously required to create plugins.


Returns the [PluginManager](../classes/PluginManager.md) which is a deprecated singleton that was
previously required to create plugins. It still has some applicable uses,
such as if you need to create a [Plugin](../classes/Plugin.md) object from Studio's
[Command Bar](../../../studio/ui-overview.md#command-bar).


**Returns**

- result (`PluginManager`): The PluginManager singleton instance.


### printidentity

Prints "Current identity is X", where X corresponds to the current
thread's security context level.


Prints `Current identity is [ID]` to the output, where [ID] corresponds to
the current thread's security context level.


**Parameters**

- prefix (`string`): A custom string to print before the identity number; if omitted,
defaults to "Current identity is".


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

### settings

Returns the [GlobalSettings](../classes/GlobalSettings.md) object, which can be used to access
settings objects that configure Roblox Studio's behavior.


Returns the [GlobalSettings](../classes/GlobalSettings.md) object, which can be used to access the
settings objects that are used in Roblox Studio's settings menu.


**Returns**

- result (`GlobalSettings`): The GlobalSettings singleton used to access Roblox Studio's settings
objects.


### spawn

Calls a function immediately through the engine scheduler, with
throttling.


Runs the specified callback function in a separate thread, without
yielding the current thread.

The function will be executed the next time Roblox's Task Scheduler runs
an update cycle. This delay will take at least 29 milliseconds but can
arbitrarily take longer, depending on the target framerate and various
throttling conditions.

The callback function is invoked with two arguments:

1. The first being the amount of time which elapsed from when spawn was
   called to when the function was invoked.
2. The second being equivalent to elapsedTime() or roughly how long the
   engine has been running.


**Parameters**

- callback (`function`): The function that will be executed.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Code Samples:** ["RobloxGlobals-spawn"]

**Deprecation Message:** This method has been superseded by `Library.task.spawn()` and should not
be used for future work.


### stats

Returns the Stats service.


Returns the [Stats](../classes/Stats.md) service. It is preferred that developers use
[ServiceProvider:GetService()](../classes/ServiceProvider.md) to retrieve it instead.


**Returns**

- result (`Stats`): The Stats service instance.


**Tags:** ["Deprecated"]

### tick

Returns the amount of time in seconds since the Unix epoch according to
this device's time.


Returns how much time has elapsed, in seconds, since the Unix epoch, on
the current local session's computer. The Unix epoch is represented by
00:00:00 on 1 January 1970.

`tick()` isn't officially deprecated, but has a variety of issues. It can
be off by up to one second and returns inconsistent results across time
zones and operating systems. Use [os.time()](../libraries/os.md),
[os.clock()](../libraries/os.md), or `RobloxGlobals.time()` instead. Also
consider [DateTime.UnixTimestamp](../datatypes/DateTime.md) and
[DateTime.UnixTimestampMillis](../datatypes/DateTime.md).


**Returns**

- result (`number`): The elapsed time, in seconds, since the Unix epoch (January 1, 1970)
according to the local device clock.


### time

Returns the amount of time in seconds that has elapsed since the current
game instance started running.


Returns the amount of time, in seconds, that has elapsed since the current
game instance started running. If the current game instance is not
running, this will be `0`.

If [Workspace.AuthorityMode](../classes/Workspace.md) is [AuthorityMode.Server](../enums/AuthorityMode.md), this
value is synchronized between client and server.


**Returns**

- result (`number`): The elapsed time, in seconds, since the current game instance started
running.


### typeof

Returns the type of the given object as a string, also supporting
Roblox-specific types (e.g. Vector3).


Returns the type of the object specified, as a string. This function is
more accurate than Luau's native `type` function, as it does not denote
Roblox-specific types as `userdata`.


**Parameters**

- object (`Variant`): The Luau type that will have its type checked.


**Returns**

- result (`string`): A string representation of the object's type, including
Roblox-specific types such as "Vector3" or "CFrame".


### UserSettings

Returns the UserSettings object, which is used to read information from
the current user's game menu settings.


Returns the [UserSettings](../classes/UserSettings.md) object, which is used to read information
from the current user's game menu settings.


**Returns**

- result (`UserSettings`): The UserSettings singleton instance.


### version

Returns the current version of Roblox as a string, which includes the
generation, version, patch and commit.


Returns the current version of Roblox as a string. The integers in the
version string are separated by periods, and each integers represent the
following, in order:

- Generation - The current generation of the application shell that is
  hosting the client.
- Version - The current release version of Roblox.
- Patch - The current patch number for this version of Roblox.
- Commit - The ID of the last internal commit that was accepted into this
  version of the client.


**Returns**

- result (`string`): A period-separated version string in the format
"generation.version.patch.commit".


**Tags:** ["Deprecated"]

### wait

Yields the current thread until the specified amount of time in seconds
have elapsed, with throttling.


Yields the current thread until the specified amount of seconds have
elapsed.

The delay will have a minimum duration of 29 milliseconds, but this
minimum may be higher depending on the target framerate and various
throttling conditions. If the `seconds` parameter is not specified, the
minimum duration will be used. This function returns:

- Actual time yielded (in seconds).
- Total time since the software was initialized (in seconds).


**Parameters**

- seconds (`number`): Specifies how long the thread should yield for.


**Returns**

- result (`number`): The actual time yielded, in seconds.


- result (`number`): The total time elapsed since the engine started, in seconds.


**Tags:** ["Deprecated"]

**Deprecation Message:** This method has been superseded by `Library.task.wait()` and should not be
used for future work.


### warn

Behaves similarly to print, except with more distinct formatting (yellow);
intended for messages which describe potential problems.


Behaves identically to Luau's print function, except the output is styled
as a warning, with yellow text and a timestamp. This function accepts any
number of arguments, and will attempt to convert them into strings which
will then be joined together with spaces between them.


**Parameters**

- params (`Tuple`): This function accepts any number of arguments, and will attempt to
convert them into strings which will then be joined together with
spaces between them.


**Returns**

- result (`()`): 

### ypcall

Legacy function to work around an old task scheduling limitation of
`LuaGlobals.pcall()`.


Legacy function to work around an old task scheduling limitation of
`LuaGlobals.pcall()`; should not be used for new work (use
`LuaGlobals.pcall()` instead).


**Parameters**

- f (`function`): The function to be called in protected mode.


- args (`Tuple`): Additional arguments to pass to the function.


**Returns**

- result (`bool`): Whether the function executed successfully without raising an error.


- result (`Variant`): The return values of the function on success, or the error message on
failure.


**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20globals.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Globals.md#roblox-globals) — 22 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
