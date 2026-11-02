---
title: AnalyticsService:LogCustomEvent — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnalyticsService/methods/AnalyticsService:LogCustomEvent
owner: AnalyticsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnalyticsService.yaml
source_sha256: 6318b536d06d2e7c21550660d5c381680fdf72bf6ac76158c0eee2ef63f49123
member_sha256: dd796ee3312980db206cae383a14ff0c72bd17d4632a2084f7070ba981455884
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnalyticsService:LogCustomEvent — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnalyticsService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#analyticsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnalyticsService:LogCustomEvent(player: Player, eventName: string, value: double = 1, customFields: Dictionary = nil) -> ()
```

Logs an event used to track custom metrics of a user in experience.

Logs an event used to track custom metrics of a user in experience. For
more information, see
[Custom events](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/analytics/custom-events.md).

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user who triggered the event.

**eventName** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the custom event.

**value** — `double`

Default field: `1`.

The value of the event that will be used in aggregation.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Log-Custom-Event"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogCustomEvent) · [Exact member record](../../../Records/Members/092b1274c6238cf854c5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
