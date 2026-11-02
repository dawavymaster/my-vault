---
title: LogService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/LogService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LogService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that allows you to read outputted text.


`LogService` allows you to log structured log entries and read outputted text.
For logging scoped to a named, hierarchical path, use
[LogService:GetLogger()](LogService.md) to obtain a [Logger](Logger.md).

#### Template Syntax

Methods that accept a `context` table support `{key}` template placeholders in
the message string. To include a literal brace character in the output, use
double braces: `{{` produces a literal `{` and `}}` produces a literal `}`.

```lua
local LogService = game:GetService("LogService")

LogService:Info("Value = {{result}}: {val}", {val = 42})
-- Output: "Value = {result}: 42"
```

#### Context Values

The `context` table accepts any value type. Non-serializable values are
automatically converted to strings in the stored context:

- **Instances** are stored as their full path (e.g.,
  `"Workspace.MyModel.Part"`)
- **Functions** are stored as `"<function>"`
- **Other non-primitive types** are stored using their `tostring()`
  representation

Mixed tables (tables with both string and numeric keys) and pure arrays are
accepted. Numeric keys are converted to string keys (e.g., index `1` becomes
key `"1"`). If a numeric key collides with an existing string key, the
explicit string key takes precedence.

```lua
local LogService = game:GetService("LogService")

-- Instance values are converted to their full path
LogService:Info("Touched {part}", {part = workspace.MyPart})
-- Context stores: {part = "Workspace.MyPart"}

-- Mixed tables are accepted; numeric keys become string keys
LogService:Info("Player {name}", {name = "Alice", 1, 2, 3})
-- Context stores: {name = "Alice", ["1"] = 1, ["2"] = 2, ["3"] = 3}
```

#### Warning

This service might have unexpected or unreliable behavior and content might be
truncated. Don't rely on contents of events and messages emitted by this
service for any important game logic.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### LogService:ClearOutput

Clears Roblox Studio's **Output** window.


Clears Roblox Studio's **Output** window. The log history is also cleared,
such that [LogService:GetLogHistory()](LogService.md) will not return any entries
from before the `ClearOutput()` call.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### LogService:Error

Logs a message at the [MessageType.MessageError](../enums/MessageType.md) level and throws a
structured error with optional context.


Logs a message at the [MessageType.MessageError](../enums/MessageType.md) level and throws a
structured error with optional context. As this method always throws, use
`LuaGlobals.pcall()` to catch the error. The thrown error is a
table with `message`, `template`, `context`, and `stack` fields, and a
`__tostring` metamethod that returns the rendered message.

When a `context` table is provided, template placeholders like `{key}` in
the message are replaced with the corresponding context values.

```lua
local LogService = game:GetService("LogService")

local ok, err = pcall(function()
	LogService:Error("Failed: {reason}", {reason = "timeout"})
end)
-- ok is false
-- err.message == "Failed: timeout"
-- err.context == {reason = "timeout"}
-- tostring(err) == "Failed: timeout"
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

### LogService:GetLogHistory

Returns a table of tables, each with the message string, message type, and
timestamp of a message that the client displays in the **Output** window.


Returns a table of tables, each with the message string, message type, and
timestamp of a message that the client displays in the **Output** window.
Each inner table contains the following keys:

- `message` (string) -- the rendered message text.
- `messageType` ([MessageType](https://create.roblox.com/docs/reference/engine/enums/MessageType.md%29) -- the log level (MessageOutput,
  MessageInfo, MessageWarning, or MessageError).
- `timestamp` (number) -- the time the message was emitted, in seconds.
- `context` (dictionary) -- the structured key-value pairs if the message
  was emitted via a structured logging method; absent otherwise.

The history is capped at a maximum of 512 entries by default. Calling
[LogService:ClearOutput()](LogService.md) empties the history, so subsequent calls
return only entries logged after the clear.


**Returns**

- result (`Array`): An array of tables, each containing `message` (string), `messageType`
([MessageType](https://create.roblox.com/docs/reference/engine/enums/MessageType.md%29), `timestamp` (number, in seconds), and optionally
`context` (dictionary) for entries logged with structured context.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### LogService:GetLogger

Returns a top-level [Logger](Logger.md) with the given name, creating it if it
does not already exist.


Returns the top-level logger with the given `name`, creating it if it does
not already exist. Calling this with the same name repeatedly returns the
same logger instance for as long as a reference to it is held. Use the
returned [Logger](Logger.md) to emit structured log entries scoped to a
hierarchical path, and [Logger:GetLogger()](Logger.md) to create nested child
loggers.

This method raises an error if the name is empty, contains a `.`, or
contains control characters, or if the maximum number of live loggers has
been exceeded.

```lua
local LogService = game:GetService("LogService")

local combat = LogService:GetLogger("Combat")
combat:Info("Match started with {count} players", {count = 8})
```


**Parameters**

- name (`string`): The name of the logger. Must be non-empty, must not contain a `.`
character, and must not contain control characters.


**Returns**

- result (`Logger`): A [Logger](Logger.md) whose [Logger.Name](Logger.md) and [Logger.FullPath](Logger.md)
both equal `name`.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Logging"]

### LogService:Info

Logs a message at the [MessageType.MessageInfo](../enums/MessageType.md) level with optional
structured context.


Logs a message at the [MessageType.MessageInfo](../enums/MessageType.md) level. When a
`context` table is provided, template placeholders like `{key}` in the
message are replaced with the corresponding context values. The context is
preserved as structured data for display in the Developer Console and
Studio's **Output** window.

```lua
local LogService = game:GetService("LogService")

LogService:Info("User {name} has {count} items", {name = "Alice", count = 42})
-- Output: "User Alice has 42 items"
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

### LogService:Log

Logs a message at the specified level with optional structured context.


Logs a message at the specified [MessageType](../enums/MessageType.md) level. This is a
general-purpose method that combines the functionality of
[Output()](LogService.md), [Info()](LogService.md),
[Warn()](LogService.md), and [Error()](LogService.md)
into a single call with an explicit message type parameter.

When `messageType` is [MessageType.MessageError](../enums/MessageType.md), this method throws
a structured error object (same behavior as
[Error()](https://create.roblox.com/docs/reference/engine/classes/LogService.md%29).

```lua
local LogService = game:GetService("LogService")

LogService:Log(Enum.MessageType.MessageInfo, "Event {action}", {action = "click"})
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

### LogService:Output

Logs a message at the [MessageType.MessageOutput](../enums/MessageType.md) level with optional
structured context.


Logs a message at the [MessageType.MessageOutput](../enums/MessageType.md) level. When a
`context` table is provided, template placeholders like `{key}` in the
message are replaced with the corresponding context values. The context is
preserved as structured data for display in the Developer Console and
Studio's **Output** window.

```lua
local LogService = game:GetService("LogService")

LogService:Output("Player {name} joined", {name = "Alice"})
-- Output: "Player Alice joined"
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

### LogService:Warn

Logs a message at the [MessageType.MessageWarning](../enums/MessageType.md) level with
optional structured context.


Logs a message at the [MessageType.MessageWarning](../enums/MessageType.md) level with
optional structured context. When a `context` table is provided, template
placeholders like `{key}` in the message are replaced with the
corresponding context values. The context is preserved as structured data
for display in the Developer Console and Studio's **Output** window.

```lua
local LogService = game:GetService("LogService")

LogService:Warn("Memory usage at {pct}%", {pct = 95})
-- Output: "Memory usage at 95%"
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

## Events

### LogService.MessageOut

Fires when the client outputs text.


Fires whenever a message is logged through the engine's output system,
including calls to `LuaGlobals.print()`,
`RobloxGlobals.warn()`, and the structured logging methods on
[LogService](LogService.md). The `message` parameter contains the fully rendered
text (template placeholders already replaced). The `context` parameter
carries the structured key-value pairs when the message was emitted via a
method that accepts a context table; otherwise it is nil.

```lua
local LogService = game:GetService("LogService")

LogService.MessageOut:Connect(function(message, messageType, context)
	if messageType == Enum.MessageType.MessageError then
		print("Error:", message)
	end
	if context then
		-- Access structured data from structured logging calls
		for key, value in context do
			print(key, "=", value)
		end
	end
end)
```


**Code Samples:** ["LogService-MessageOut1"]

**Parameters**

- message (`string`): The fully rendered message string after any template placeholder
substitution.


- messageType (`MessageType`): A [MessageType](../enums/MessageType.md) value indicating the severity level of the
message.


- context (`Dictionary`): A dictionary of key-value pairs provided when the message was logged
via a structured logging method ([LogService:Output()](LogService.md),
[LogService:Info()](LogService.md), [LogService:Warn()](LogService.md), or
[LogService:Error()](https://create.roblox.com/docs/reference/engine/classes/LogService.md%29), or nil if no context was supplied.


**Security:** None

**Capabilities:** ["Logging"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#logservice) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
