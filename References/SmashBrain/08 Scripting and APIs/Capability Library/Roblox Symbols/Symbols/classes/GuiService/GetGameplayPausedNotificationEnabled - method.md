---
title: GuiService:GetGameplayPausedNotificationEnabled — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiService/methods/GuiService:GetGameplayPausedNotificationEnabled
owner: GuiService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiService.yaml
source_sha256: 581011d8695bc9b8bc85908f82313432abd58504462bbe128b41b7efac77269e
member_sha256: 324f25d61063dacadb4ec429fd11016d7f3920c5286a2639b65edacba5aa7975
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiService:GetGameplayPausedNotificationEnabled — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GuiService:GetGameplayPausedNotificationEnabled() -> boolean
```

Returns whether or not the [Player.GameplayPaused](../Player/GameplayPaused%20-%20property.md) notification has
been disabled.

This method returns whether or not the [Player.GameplayPaused](../Player/GameplayPaused%20-%20property.md)
notification has been disabled through
[SetGameplayPausedNotificationEnabled()](SetGameplayPausedNotificationEnabled%20-%20method.md).

See also [Workspace.StreamingIntegrityMode](../Workspace/StreamingIntegrityMode%20-%20property.md) and
[StreamingIntegrityMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StreamingIntegrityMode.md) for more details on when gameplay is paused.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

Whether or not the [Player.GameplayPaused](../Player/GameplayPaused%20-%20property.md) notification has been
disabled.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiService#GetGameplayPausedNotificationEnabled) · [Exact member record](../../../Records/Members/d654a6c3c810b9df8fae.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
