---
title: LogService:GetLogger — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LogService/methods/LogService:GetLogger
owner: LogService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LogService.yaml
source_sha256: f85b35852b31216963a3b581e00c10508b4c2158094858a8ea544f5057698dc7
member_sha256: 60f0692e29bcf62a2cf95cd877c0e35a2183d865faa34efd6651fecd47e7da0f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LogService:GetLogger — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LogService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#logservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LogService:GetLogger(name: string) -> Logger
```

Returns a top-level [Logger](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Logger.md) with the given name, creating it if it
does not already exist.

Returns the top-level logger with the given `name`, creating it if it does
not already exist. Calling this with the same name repeatedly returns the
same logger instance for as long as a reference to it is held. Use the
returned [Logger](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Logger.md) to emit structured log entries scoped to a
hierarchical path, and [Logger:GetLogger()](../Logger/GetLogger%20-%20method.md) to create nested child
loggers.

This method raises an error if the name is empty, contains a `.`, or
contains control characters, or if the maximum number of live loggers has
been exceeded.

```lua
local LogService = game:GetService("LogService")

local combat = LogService:GetLogger("Combat")
combat:Info("Match started with {count} players", {count = 8})
```

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the logger. Must be non-empty, must not contain a `.`
character, and must not contain control characters.

### Returns

**Result 1** — `Logger` — [Logger](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Logger.md)

A [Logger](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Logger.md) whose [Logger.Name](../Logger/Name%20-%20property.md) and [Logger.FullPath](../Logger/FullPath%20-%20property.md)
both equal `name`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LogService#GetLogger) · [Exact member record](../../../Records/Members/6e5aa8cefb17fcbd1d8b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
