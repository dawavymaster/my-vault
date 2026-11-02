---
title: RemoteCommandService:GetExecutingPlayer — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RemoteCommandService/methods/RemoteCommandService:GetExecutingPlayer
owner: RemoteCommandService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RemoteCommandService.yaml
source_sha256: 55dd66909c438d5602b6bcfddc540a4da129ad5c858e313bfe38ff427cff53f0
member_sha256: 943e98c47d0cd61cf2ef20ab88ddb4455a68b91b9fbe78400229850c0a25a065
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteCommandService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RemoteCommandService:GetExecutingPlayer — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteCommandService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#remotecommandservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RemoteCommandService:GetExecutingPlayer() -> Player
```

Returns the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) for the Studio collaborator who started the
command that is currently executing.

Call this from inside a running command on the collaborative editing
server to find the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) that represents the collaborator who
submitted it. The server compares the command's originating network
address against the connected players and returns the matching
[Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md), or `nil` when no player matches.

This method may only be called from within an active persistent command,
and raises an error if there is no such command, such as when called from
a one-shot command or after the command has stopped.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) representing the collaborator who started the
running command, or `nil` if no connected player matches.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteCommandService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RemoteCommandService#GetExecutingPlayer) · [Exact member record](../../../Records/Members/1a4fff0f3fa11b3f5ebc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
