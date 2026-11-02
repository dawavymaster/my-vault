---
title: FlagStand.FlagCaptured — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/FlagStand/events/FlagStand.FlagCaptured
owner: FlagStand
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/FlagStand.yaml
source_sha256: 75fd91c352f032963246d55c5ce58708ce6960291f867c5b2d37e4afa2189380
member_sha256: dae3eee579e461c0cf78bcfd6f322e6007b179c184f875bc5c38c287f30e00ac
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FlagStand.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FlagStand.FlagCaptured — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FlagStand.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#flagstand) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

The FlagStand and Flag are deprecated objects that were used to make 'capture
the flag' style games. Developers are advised to design their own systems
which will be more flexible and reliable.

Owner declared inheritance: [Part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Part.md).

### Declaration

```text
FlagStand.FlagCaptured(player: Instance)
```

Fires when a player bearing an opposing flag, and having the same
[Player.TeamColor](../Player/TeamColor%20-%20property.md) as the stand, touches the [FlagStand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FlagStand.md).

This event fires when a player bearing an opposing flag, and having the
same [Player.TeamColor](../Player/TeamColor%20-%20property.md) as the stand, touches the [FlagStand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FlagStand.md).

The [Flag](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Flag.md) and [FlagStand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FlagStand.md) objects were created to allow
developers to make 'capture the flag' style games quickly.

### Deprecation notice

This event was a part of the now deprecated [Flag](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Flag.md) service. It
should not be used in new work.

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FlagStand.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/FlagStand#FlagCaptured) · [Exact member record](../../../Records/Members/edbabf2d53f7693cc0a5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
