---
title: Logger:GetLogger — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Logger/methods/Logger:GetLogger
owner: Logger
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Logger.yaml
source_sha256: 5d56135ad1324decf146e35b649168687fa893eba79b8339169486fd4d1beffb
member_sha256: 9dbde7e6383510ba96d29981553927c0734ab3e18b0a25529686d12e2190a850
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Logger.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Logger:GetLogger — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Logger.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#logger) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
Logger:GetLogger(name: string) -> Logger
```

Returns a child logger with the given name, creating it if it does not
already exist.

Returns the child logger with the given `name`, creating it if it does not
already exist. Calling this with the same name repeatedly returns the same
logger instance for as long as a reference to it is held. The returned
logger's [Logger.FullPath](FullPath%20-%20property.md) is this logger's full path followed by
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

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the child logger. Must be non-empty, must not contain a
`.` character, and must not contain control characters.

### Returns

**Result 1** — `Logger` — [Logger](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Logger.md)

The child [Logger](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Logger.md) whose full path is this logger's full path
followed by `.name`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Logger.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Logger#GetLogger) · [Exact member record](../../../Records/Members/5d04980a27365d443531.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
