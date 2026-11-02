---
title: Logger — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Logger.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Logger.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Logger

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Logger.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A named logger that emits structured log entries scoped to a hierarchical
path.


A `Logger` emits structured log entries that are tagged with a hierarchical
name, letting you group related messages by subsystem or feature. Obtain a
top-level logger from [LogService:GetLogger()](LogService.md), then create nested child
loggers with [Logger:GetLogger()](Logger.md). Each logger has a short
[Logger.Name](Logger.md) and a dot-joined [Logger.FullPath](Logger.md) built from its
ancestry (for example a logger named `Damage` created from a logger named
`Combat` has the full path `Combat.Damage`).

```lua
local LogService = game:GetService("LogService")

local combat = LogService:GetLogger("Combat")
local damage = combat:GetLogger("Damage")

print(damage.Name)      --> Damage
print(damage.FullPath)  --> Combat.Damage

damage:Info("Dealt {amount} damage to {target}", {amount = 25, target = "Goblin"})
```

Loggers behave the same as the structured logging methods on
[LogService](LogService.md): messages flow to the **Output** window, the Developer
Console, and [LogService.MessageOut](LogService.md), and are included in
[LogService:GetLogHistory()](LogService.md) tagged with the logger's full path.

#### Hierarchy and Propagation

When a message is logged on a logger, its [Logger.MessageOut](Logger.md) event
fires on that logger **and** on every ancestor up to the root. This lets you
attach a listener on a parent logger to observe all messages emitted by its
descendants. The message is emitted to the engine's output system exactly
once, tagged with the originating logger's full path.

#### Template Syntax and Context

The logging methods accept the same `{key}` template placeholders and
`context` tables as the structured logging methods on [LogService](LogService.md). See
[LogService](LogService.md) for details on template syntax and how context values are
stored.

#### Lifetime

A logger remains valid as long as you hold a reference to it. Once all
references to a logger (and its descendants) are released, it is reclaimed,
and calling any method on a stale logger raises an error. The number of live
loggers and the length of a logger's full path are both bounded; exceeding
either limit raises an error from [Logger:GetLogger()](Logger.md).

#### Warning

This class might have unexpected or unreliable behavior and content might be
truncated. Don't rely on contents of events and messages emitted by loggers
for any important game logic.


**Inherits:** [Object](Object.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### Logger.Name

The name segment of this logger within its parent.


The name of this logger as supplied to [LogService:GetLogger()](LogService.md) or
[Logger:GetLogger()](Logger.md). This is a single path segment and never
contains a `.` character. Use [Logger.FullPath](Logger.md) for the complete
dot-joined path.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Logging"]

### Logger.FullPath

The dot-joined path of this logger from the root logger.


The full path of this logger, formed by joining the [Logger.Name](Logger.md) of
each logger from the root down to this one with `.` separators. For a
top-level logger the full path equals its name. Messages logged through
this logger are tagged with this full path in
[LogService:GetLogHistory()](LogService.md).


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Logging"]

## Methods

### Logger:GetLogger

Returns a child logger with the given name, creating it if it does not
already exist.


Returns the child logger with the given `name`, creating it if it does not
already exist. Calling this with the same name repeatedly returns the same
logger instance for as long as a reference to it is held. The returned
logger's [Logger.FullPath](Logger.md) is this logger's full path followed by
`.` and `name`.

This method raises an error if the name is empty, contains a `.`, or
contains control characters, if the resulting full path is too long, or if
the maximum number of live loggers has been exceeded.

```lua
local LogService = game:GetService("LogService")

local network = LogService:GetLogger("Network")
local http = network:GetLogger("Http")

print(http.FullPath)  --> Network.Http
```


**Parameters**

- name (`string`): The name of the child logger. Must be non-empty, must not contain a
`.` character, and must not contain control characters.


**Returns**

- result (`Logger`): The child [Logger](Logger.md) whose full path is this logger's full path
followed by `.name`.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### Logger:Output

Logs a message at the [MessageType.MessageOutput](../enums/MessageType.md) level with optional
structured context.


Logs a message at the [MessageType.MessageOutput](../enums/MessageType.md) level, tagged with
this logger's [Logger.FullPath](Logger.md). When a `context` table is provided,
template placeholders like `{key}` in the message are replaced with the
corresponding context values, and the context is preserved as structured
data for display in the Developer Console and Studio's **Output** window.

```lua
local LogService = game:GetService("LogService")
local logger = LogService:GetLogger("Shop")

logger:Output("Player {name} opened the shop", {name = "Alice"})
-- Output: "Player Alice opened the shop"
```


**Parameters**

- message (`string`): The message string. Supports `{key}` template placeholders when a
context table is provided.


- context (`Dictionary`): An optional dictionary of key-value pairs. When provided, `{key}`
placeholders in the message are replaced with the corresponding
values.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### Logger:Info

Logs a message at the [MessageType.MessageInfo](../enums/MessageType.md) level with optional
structured context.


Logs a message at the [MessageType.MessageInfo](../enums/MessageType.md) level, tagged with
this logger's [Logger.FullPath](Logger.md). When a `context` table is provided,
template placeholders like `{key}` in the message are replaced with the
corresponding context values.

```lua
local LogService = game:GetService("LogService")
local logger = LogService:GetLogger("Combat")

logger:Info("Dealt {amount} damage", {amount = 42})
-- Output: "Dealt 42 damage"
```


**Parameters**

- message (`string`): The message string. Supports `{key}` template placeholders when a
context table is provided.


- context (`Dictionary`): An optional dictionary of key-value pairs. When provided, `{key}`
placeholders in the message are replaced with the corresponding
values.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### Logger:Warn

Logs a message at the [MessageType.MessageWarning](../enums/MessageType.md) level with
optional structured context.


Logs a message at the [MessageType.MessageWarning](../enums/MessageType.md) level, tagged with
this logger's [Logger.FullPath](Logger.md). When a `context` table is provided,
template placeholders like `{key}` in the message are replaced with the
corresponding context values.

```lua
local LogService = game:GetService("LogService")
local logger = LogService:GetLogger("Combat")

logger:Warn("Health low: {hp}", {hp = 5})
-- Output: "Health low: 5"
```


**Parameters**

- message (`string`): The message string. Supports `{key}` template placeholders when a
context table is provided.


- context (`Dictionary`): An optional dictionary of key-value pairs. When provided, `{key}`
placeholders in the message are replaced with the corresponding
values.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### Logger:Error

Logs a message at the [MessageType.MessageError](../enums/MessageType.md) level with optional
structured context.


Logs a message at the [MessageType.MessageError](../enums/MessageType.md) level, tagged with
this logger's [Logger.FullPath](Logger.md). Unlike [LogService:Error()](LogService.md),
this method emits an error-level log entry and returns normally; it does
**not** throw. When a `context` table is provided, template placeholders
like `{key}` in the message are replaced with the corresponding context
values.

```lua
local LogService = game:GetService("LogService")
local logger = LogService:GetLogger("Network")

logger:Error("Request failed: {reason}", {reason = "timeout"})
-- Emits an error-level log; execution continues.
```


**Parameters**

- message (`string`): The message string. Supports `{key}` template placeholders when a
context table is provided.


- context (`Dictionary`): An optional dictionary of key-value pairs. When provided, `{key}`
placeholders in the message are replaced with the corresponding
values.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### Logger:Log

Logs a message at the specified level with optional structured context.


Logs a message at the specified [MessageType](../enums/MessageType.md) level, tagged with this
logger's [Logger.FullPath](Logger.md). This is a general-purpose method that
combines [Output()](Logger.md), [Info()](Logger.md),
[Warn()](Logger.md), and [Error()](Logger.md) into a
single call with an explicit message type parameter. Unlike
[LogService:Log()](LogService.md), passing [MessageType.MessageError](../enums/MessageType.md) emits an
error-level log and returns normally rather than throwing.

```lua
local LogService = game:GetService("LogService")
local logger = LogService:GetLogger("Combat")

logger:Log(Enum.MessageType.MessageInfo, "Event {action}", {action = "spawn"})
```


**Parameters**

- messageType (`MessageType`): The [MessageType](../enums/MessageType.md) specifying the log level.


- message (`string`): The message string. Supports `{key}` template placeholders when a
context table is provided.


- context (`Dictionary`): An optional dictionary of key-value pairs. When provided, `{key}`
placeholders in the message are replaced with the corresponding
values.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

## Events

### Logger.MessageOut

Fires when a message is logged through this logger or any of its
descendants.


Fires whenever a message is logged through this logger or any logger
beneath it in the hierarchy. Because a logged message fires `MessageOut`
on the originating logger and each of its ancestors, a listener attached
to a parent logger observes every message emitted by its descendants. The
`message` parameter contains the fully rendered text (template
placeholders already replaced), and the `context` parameter carries the
structured key-value pairs when the message was logged with a context
table; otherwise it is nil.

```lua
local LogService = game:GetService("LogService")
local combat = LogService:GetLogger("Combat")

combat.MessageOut:Connect(function(message, messageType, context)
	print("[Combat]", message)
end)

-- A message logged on a descendant also fires the parent's MessageOut.
combat:GetLogger("Damage"):Info("Hit for {amount}", {amount = 10})
-- Prints: [Combat] Hit for 10
```


**Parameters**

- message (`string`): The fully rendered message string after any template placeholder
substitution.


- messageType (`MessageType`): A [MessageType](../enums/MessageType.md) value indicating the severity level of the
message.


- context (`Dictionary`): A dictionary of key-value pairs provided when the message was logged,
or nil if no context was supplied.


**Security:** None

**Capabilities:** ["Logging"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#logger) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
