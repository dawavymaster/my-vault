---
title: LogService:GetLogHistory — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LogService/methods/LogService:GetLogHistory
owner: LogService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LogService.yaml
source_sha256: f85b35852b31216963a3b581e00c10508b4c2158094858a8ea544f5057698dc7
member_sha256: 18c88d7e85482601a736bccd22673effa950b686d9cce67775d600ecab54f1e4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LogService:GetLogHistory — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LogService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#logservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LogService:GetLogHistory() -> Array
```

Returns a table of tables, each with the message string, message type, and
timestamp of a message that the client displays in the **Output** window.

Returns a table of tables, each with the message string, message type, and
timestamp of a message that the client displays in the **Output** window.
Each inner table contains the following keys:

- `message` (string) -- the rendered message text.
- `messageType` ([MessageType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MessageType.md)) -- the log level (MessageOutput,
  MessageInfo, MessageWarning, or MessageError).
- `timestamp` (number) -- the time the message was emitted, in seconds.
- `context` (dictionary) -- the structured key-value pairs if the message
  was emitted via a structured logging method; absent otherwise.

The history is capped at a maximum of 512 entries by default. Calling
[LogService:ClearOutput()](ClearOutput%20-%20method.md) empties the history, so subsequent calls
return only entries logged after the clear.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of tables, each containing `message` (string), `messageType`
([MessageType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/MessageType.md)), `timestamp` (number, in seconds), and optionally
`context` (dictionary) for entries logged with structured context.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Logging"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LogService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LogService#GetLogHistory) · [Exact member record](../../../Records/Members/eb3fa1803c0fb944d322.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
