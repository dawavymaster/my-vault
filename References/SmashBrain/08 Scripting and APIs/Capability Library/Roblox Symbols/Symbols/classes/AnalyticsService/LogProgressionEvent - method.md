---
title: AnalyticsService:LogProgressionEvent — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnalyticsService/methods/AnalyticsService:LogProgressionEvent
owner: AnalyticsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnalyticsService.yaml
source_sha256: 6318b536d06d2e7c21550660d5c381680fdf72bf6ac76158c0eee2ef63f49123
member_sha256: 7c2be600b1b1586cd927c382eb10e59d7f963506e1ccee5a250e6831d1c436b6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnalyticsService:LogProgressionEvent — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnalyticsService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#analyticsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnalyticsService:LogProgressionEvent(player: Player, progressionPathName: string, status: AnalyticsProgressionType, level: int, levelName: string, customFields: Dictionary = nil) -> ()
```

Logs an event for when a user has started, completed, or failed a level
attempt.

Logs an event for when a user has started, completed, or failed a level
attempt. This event does not currently display in any Roblox-provided
charts.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player who triggered the event.

**progressionPathName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the progression path this event belongs to, such as a
world, chapter, or level group. This groups related progression events
together. Cannot be empty and cannot contain a comma `,`, double quote
`"`, single quote `'`, or newline character.

**status** — `AnalyticsProgressionType` — [AnalyticsProgressionType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnalyticsProgressionType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The progression status to record, provided as an
[AnalyticsProgressionType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnalyticsProgressionType.md) value such as `Start`, `Complete`, or
`Fail`. The [AnalyticsService:LogProgressionStartEvent()](LogProgressionStartEvent%20-%20method.md),
[AnalyticsService:LogProgressionCompleteEvent()](LogProgressionCompleteEvent%20-%20method.md), and
[AnalyticsService:LogProgressionFailEvent()](LogProgressionFailEvent%20-%20method.md) methods are
shortcuts that set this status for you.

**level** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The numeric level the player is progressing through within the
progression path.

**levelName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the level associated with this event. This field is used
for display purposes in Roblox-provided charts.

**customFields** — `Dictionary`

Default field: `"nil"`.

Optional dictionary of custom fields that will provide breakdowns in
Roblox-provided charts. Only specific keys, provided by
[AnalyticsCustomFieldKeys](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnalyticsCustomFieldKeys.md), will be used for these breakdowns.
Limited to 8,000 unique combinations of values across the three custom
fields per experience.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogProgressionEvent) · [Exact member record](../../../Records/Members/a39869df5e90db94aa9a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
