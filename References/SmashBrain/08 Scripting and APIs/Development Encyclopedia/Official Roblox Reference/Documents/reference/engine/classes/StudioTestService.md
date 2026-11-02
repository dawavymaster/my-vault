---
title: StudioTestService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StudioTestService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTestService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioTestService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTestService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service allowing plugins to automate and customize Test and Run mode testing.


`StudioTestService` allows plugins to automate and customize Test and Run mode
testing. With `StudioTestService`, your plugins can launch tests that jump
straight to a specific part of your game, or run complex code tests
automatically.

You can use `StudioTestService` to start a server with multiple simulated
clients, add players mid-session, pass arguments into running tests, end tests
from the server, and trigger client disconnections, all without manually
clicking through the Test tab in Studio.

These methods complement the existing playtest automation available through
Studio's built-in MCP server. Where the MCP server's `start_stop_play` tool
starts a single Play Client session, the `StudioTestService` methods are
designed for scripted multi-client scenarios such as lobby, matchmaking, and
join/leave flow testing.

A typical multiplayer test splits across three script contexts: the plugin
that launches it, the server that drives it, and the clients that participate:

Plugin script:

```lua
local StudioTestService = game:GetService("StudioTestService")

local toolbar = plugin:CreateToolbar("STS Tests")
local button = toolbar:CreateButton("MyTest", "", "")

button.Click:Connect(function()
    button.Enabled = false
    local result = StudioTestService:ExecuteMultiplayerTestAsync(1, "MyArguments")
    assert(result == "Success!")
    print("Test finished successfully!")
    button.Enabled = true
end)
```

Server script:

```lua
local Players = game:GetService("Players")
local StudioTestService = game:GetService("StudioTestService")

assert(StudioTestService:GetTestArgs() == "MyArguments")

Players.PlayerRemoving:Connect(function(player)
    print(player.Name .. " left the experience")
    task.wait(3)
    StudioTestService:EndTest("Success!")
end)
```

Client script:

```lua
if not game:IsLoaded() then
    game.Loaded:Wait()
end

local StudioTestService = game:GetService("StudioTestService")
task.wait(3)
StudioTestService:LeaveTest()
```

##### Limitations

- `ExecuteMultiplayerTestAsync` can only be called from plugin scripts. It
  yields until the test ends, so wrap it in a coroutine if the calling plugin
  needs to remain responsive.
- `ExecuteMultiplayerTestAsync` cannot be called from inside a running test.
- `ExecuteMultiplayerTestAsync` supports up to 8 simulated clients per test
  session.
- Only one multiplayer test session can run at a time per Studio instance.
- `AddPlayers` and `EndTest` must be called from the server DataModel of a
  running test.
- `CanLeaveTest` and `LeaveTest` must be called from a client DataModel.
- `GetTestArgs` currently has a known issue when called from a client
  LocalScript.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### StudioTestService.EditModeActive

Plugin-facing. Indicates whether the session is the idle edit
[DataModel](DataModel.md) with no Studio test session running.


Plugin-facing; requires plugin security and is readable only from plugins
and the command bar. Indicates whether the session is the edit
[DataModel](DataModel.md) with no Studio test session currently running. Defaults
to `true`.

In the edit [DataModel](DataModel.md), this is `true` while Studio is idle and
becomes `false` during an in-Studio play or Team Test session, returning
to `true` when that session stops. In the server and client
[DataModel](DataModel.md) of a running Test or Run session, it is `false`.


**Type:** boolean

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### StudioTestService:AddPlayers

Adds additional simulated clients to the running multiplayer test session.


Adds `numPlayers` additional client DataModels to the running test
session. Useful for simulating staggered joins, testing lobby-to-game
transitions under load, or reproducing race conditions that only appear
when clients connect at different times.

Must be called from the server DataModel of an active multiplayer test.

Errors if called outside of an active test, or if called from a client
DataModel.


**Code Samples:** ["StudioTestService-AddPlayers"]

**Parameters**

- numPlayers (`int`): The number of additional client DataModels to add. Must be between 1
and 8.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### StudioTestService:CanLeaveTest

Returns whether the calling client DataModel can disconnect from the test.


Returns `true` if the calling client DataModel is allowed to disconnect
from the test, and `false` otherwise. Check this before calling
`LeaveTest` to avoid errors during session teardown or during states where
disconnection is blocked.

Call from a client DataModel.


**Code Samples:** ["StudioTestService-CanLeaveTest"]

**Returns**

- result (`boolean`): `true` if the client can leave, `false` otherwise.


**Security:** None

**Thread Safety:** Unsafe

### StudioTestService:EndTest

Ends the current Studio test session from the server DataModel.


Ends the current Studio test session if called from the server
[DataModel](DataModel.md), even if the test was not started by this service.

If the test was started by
[StudioTestService:ExecutePlayModeAsync()](StudioTestService.md) or
[StudioTestService:ExecuteRunModeAsync()](StudioTestService.md), the value passed here is
returned by that method.

This method returns immediately and ends the test session asynchronously.
It errors if called from any [DataModel](DataModel.md) other than that of the
server during a running Studio test session.


**Code Samples:** ["StudioTestService-EndTest"]

**Parameters**

- value (`Variant`): Value returned to the calling
[StudioTestService:ExecutePlayModeAsync()](StudioTestService.md) or
[StudioTestService:ExecuteRunModeAsync()](StudioTestService.md) method.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### StudioTestService:ExecuteMultiplayerTestAsync

Launches a multiplayer test session and yields until it completes.


Launches a multiplayer test session with one server and `numPlayers`
client DataModels. Yields until the test completes and returns the value
passed to `EndTest` on the server.

Supports up to 8 simulated clients per test session.

The optional `args` value is forwarded to scripts running inside the test
session and can be read via `GetTestArgs`. It can be any
Roblox-serializable value, for example a string, a Color3, or a table.
Common uses include passing a test name, a timeout, or configuration
flags.

Errors if a test is already running. Errors if `numPlayers` is less than 1
or exceeds 8.


**Code Samples:** ["StudioTestService-ExecuteMultiplayerTestAsync"]

**Parameters**

- numPlayers (`int`): The number of client DataModels to create. Must be between 1 and 8.


- args (`Variant`): An optional Roblox-serializable value forwarded to scripts inside the
test session.


**Returns**

- result (`Variant`): The value passed to [StudioTestService:EndTest()](StudioTestService.md).


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioTestService:ExecutePlayModeAsync

Starts a solo Test session and yields until it ends.


Starts a solo **Test** session and yields until that session ends.

The `args` parameter can be retrieved using
[StudioTestService:GetTestArgs()](StudioTestService.md). Returns the value passed to
[StudioTestService:EndTest()](StudioTestService.md), or `nil` if the test ended by other
means.

This method errors if a test session is already running.


**Parameters**

- args (`Variant`): Argument passed to the test session, or `nil`.


**Returns**

- result (`Variant`): Value passed from [StudioTestService:EndTest()](StudioTestService.md), or `nil`.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioTestService:ExecuteRunModeAsync

Starts a Run test session and yields until it ends.


Starts a **Run** test session and yields until that session ends.

The `args` parameter can be retrieved using
[StudioTestService:GetTestArgs()](StudioTestService.md). Returns the value passed to
[StudioTestService:EndTest()](StudioTestService.md), or `nil` if the test ended by other
means.

This method errors if a test session is already running.


**Parameters**

- args (`Variant`): Argument passed to the test session, or `nil`.


**Returns**

- result (`Variant`): Value passed from [StudioTestService:EndTest()](StudioTestService.md), or `nil`.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StudioTestService:GetTestArgs

Returns the argument passed to the method that started the current test
session.


Returns the argument passed to
[StudioTestService:ExecutePlayModeAsync()](StudioTestService.md) or
[StudioTestService:ExecuteRunModeAsync()](StudioTestService.md) for the current test
session, or `nil` if the session was not started by those methods.

`GetTestArgs` returns the value as-is, preserving its type. For example,
if the plugin passed a Color3, `GetTestArgs` returns a Color3.

Note that if you call `GetTestArgs` a client `LocalScript`, it may fail.
Server-side calls work as expected.


**Code Samples:** ["StudioTestService-GetTestArgs"]

**Returns**

- result (`Variant`): Arguments passed to the test, or `nil`.


**Security:** None

**Thread Safety:** Unsafe

### StudioTestService:LeaveTest

Disconnects the calling client from the active multiplayer test.


Disconnects the calling client from the active multiplayer test. Useful
for testing player leave and reconnection logic, cleanup-on-disconnect
behavior, and leader reassignment in lobby systems.

Call from a client DataModel. Make sure to check `CanLeaveTest()` first.

Errors if the client cannot currently leave or if called from a server
DataModel.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#studiotestservice) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
