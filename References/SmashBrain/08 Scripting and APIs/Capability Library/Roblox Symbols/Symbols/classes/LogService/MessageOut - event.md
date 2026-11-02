---
title: LogService.MessageOut — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LogService/events/LogService.MessageOut
owner: LogService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LogService.yaml
source_sha256: f85b35852b31216963a3b581e00c10508b4c2158094858a8ea544f5057698dc7
member_sha256: eaf5800d3aa9cc6be348d77905f533e0f1788e0fa2647aa09dfbdebc5b5129e2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LogService.MessageOut — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LogService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#logservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LogService.MessageOut(message: string, messageType: MessageType, context: Dictionary)
```

Fires when the client outputs text.

Fires whenever a message is logged through the engine's output system,
including calls to [LuaGlobals.print()](../../globals/Luau%20globals/print%20-%20function.md),
[RobloxGlobals.warn()](../../globals/Roblox%20globals/warn%20-%20function.md), and the structured logging methods on
[LogService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LogService.md). The `message` parameter contains the fully rendered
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

### Parameters

**message** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The fully rendered message string after any template placeholder
substitution.

**messageType** — `MessageType` — [MessageType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MessageType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [MessageType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MessageType.md) value indicating the severity level of the
message.

**context** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary of key-value pairs provided when the message was logged
via a structured logging method ([LogService:Output()](Output%20-%20method.md),
[LogService:Info()](Info%20-%20method.md), [LogService:Warn()](Warn%20-%20method.md), or
[LogService:Error()](Error%20-%20method.md)), or nil if no context was supplied.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Logging"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "LogService-MessageOut1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LogService#MessageOut) · [Exact member record](../../../Records/Members/01ee4edb4d18843588e7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
