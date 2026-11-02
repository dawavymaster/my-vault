---
title: RemoteCommandService:GetReceivedUpdateSignal — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RemoteCommandService/methods/RemoteCommandService:GetReceivedUpdateSignal
owner: RemoteCommandService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RemoteCommandService.yaml
source_sha256: 55dd66909c438d5602b6bcfddc540a4da129ad5c858e313bfe38ff427cff53f0
member_sha256: 43b74235f20b25083ef0835efcf5e705cd350465605f0de20f9c9baa031b8755
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteCommandService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RemoteCommandService:GetReceivedUpdateSignal — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteCommandService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#remotecommandservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RemoteCommandService:GetReceivedUpdateSignal() -> RBXScriptSignal
```

Returns a signal that fires on the server each time the Studio client that
started the command sends it an update.

Server-side command code connects to this signal to receive data pushed
from the Studio client that started the command. The event fires with the
tuple of values the client sends, forming the client-to-server half of the
command's two-way channel.

This method may only be called from within an active persistent command,
and raises an error if there is no such command, such as when called from
a one-shot command or after the command has stopped.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `RBXScriptSignal` — [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md)

An event that fires with the values the initiating Studio client
passes each time it sends an update to the running command.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Unknown"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteCommandService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RemoteCommandService#GetReceivedUpdateSignal) · [Exact member record](../../../Records/Members/81b70e3b794a606eec49.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
