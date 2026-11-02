---
title: ChangeHistoryService:Redo — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChangeHistoryService/methods/ChangeHistoryService:Redo
owner: ChangeHistoryService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChangeHistoryService.yaml
source_sha256: 95fe52effe8142a5d802bd8855da4d1046b0742b2e8bbe4a0366c78fe0567520
member_sha256: 13634a20b592c7ba192a6a2c21befdae0351a0eda0118308855e1e992ee403f2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChangeHistoryService:Redo — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChangeHistoryService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#changehistoryservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ChangeHistoryService:Redo() -> ()
```

Re-executes the most recently undone action, advancing forward through the
undo/redo history.

Replays the waypoint immediately ahead of the current position in the
undo/redo history, redoing the action that a matching
[Undo()](Undo%20-%20method.md) had reverted, and advances the
redo pointer forward by one waypoint. After the waypoint is replayed, it
fires [OnRedo](OnRedo%20-%20event.md) with the name of the
redone waypoint.

This method raises an error if a play is already in progress, if the
service is disabled (which is always the case at runtime), or if there is
nothing left to redo. Call
[GetCanRedo()](GetCanRedo%20-%20method.md) first to confirm a
redo is available.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChangeHistoryService#Redo) · [Exact member record](../../../Records/Members/9b8ebeb850e3abebfc35.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
