---
title: ConfigService:GetConfigForPlayerAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ConfigService/methods/ConfigService:GetConfigForPlayerAsync
owner: ConfigService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ConfigService.yaml
source_sha256: 05f261a1f003ddbeb3fe56c5a989c8bc124cd60e160a3278e77ae52fa9959f31
member_sha256: fc00a8e9f1a842675954764298aefd0873d186a8fe1a6e1a32562024c908fce3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ConfigService:GetConfigForPlayerAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ConfigService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#configservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ConfigService:GetConfigForPlayerAsync(player: Player) -> ConfigSnapshot
```

Retrieves a snapshot of the latest configuration for a specific player.

Retrieves the latest available configuration as a [ConfigSnapshot](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ConfigSnapshot.md)
instance targeting to the given player. Snapshots can be refreshed to the
latest values by calling [ConfigSnapshot:Refresh()](../ConfigSnapshot/Refresh%20-%20method.md).

This function applies all experiments running for the player.

If configuration fails to load and there is no previously available
configuration, this function throws an error.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player to get the configuration for.

### Returns

**Result 1** — `ConfigSnapshot` — [ConfigSnapshot](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ConfigSnapshot.md)

A [ConfigSnapshot](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ConfigSnapshot.md) instance with the latest configuration
targeted to the player.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ConfigService#GetConfigForPlayerAsync) · [Exact member record](../../../Records/Members/c7a12d6bf0e7067019c3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
