---
title: LogService:Error — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LogService/methods/LogService:Error
owner: LogService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LogService.yaml
source_sha256: f85b35852b31216963a3b581e00c10508b4c2158094858a8ea544f5057698dc7
member_sha256: e35c4b56b9d104e888bd7b890f2a7dfd3030fcc6968d3df46651b7c192489fac
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LogService:Error — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LogService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#logservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LogService:Error(message: string, context: Dictionary = nil) -> ()
```

Logs a message at the [MessageType.MessageError](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MessageType.md) level and throws a
structured error with optional context.

Logs a message at the [MessageType.MessageError](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MessageType.md) level and throws a
structured error with optional context. As this method always throws, use
[LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) to catch the error. The thrown error is a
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

### Parameters

**message** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The message string. Supports `{key}` template placeholders when a
context table is provided.

**context** — `Dictionary`

Default field: `"nil"`.

An optional dictionary of key-value pairs. When provided, `{key}`
placeholders in the message are replaced with the corresponding
values.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Logging"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LogService#Error) · [Exact member record](../../../Records/Members/aa773092c6fea580c2c0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
