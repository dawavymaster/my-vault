---
title: AnalyticsService:FireCustomEvent — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnalyticsService/methods/AnalyticsService:FireCustomEvent
owner: AnalyticsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnalyticsService.yaml
source_sha256: 6318b536d06d2e7c21550660d5c381680fdf72bf6ac76158c0eee2ef63f49123
member_sha256: 6e6e1cad1b41ce459378f4fd4f179f76be5fc463bcac5953665495682d5a8961
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnalyticsService:FireCustomEvent — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnalyticsService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#analyticsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnalyticsService:FireCustomEvent(player: Instance, eventCategory: string, customData: Variant) -> ()
```

Fires a custom event with a custom event name and data.

This function triggers a custom event with a custom event name data.

### Deprecation notice

This deprecated function is a variant of
[AnalyticsService:LogCustomEvent()](LogCustomEvent%20-%20method.md) which should be used instead.

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player who triggered the custom event. `nil` if not player
related.

**eventCategory** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

User defined category. This should be the name of the event.

**customData** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional. User defined data, could be a string, a number or a table.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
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
  "analytics-event---custom"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#FireCustomEvent) · [Exact member record](../../../Records/Members/afca9e774e94916190cf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
