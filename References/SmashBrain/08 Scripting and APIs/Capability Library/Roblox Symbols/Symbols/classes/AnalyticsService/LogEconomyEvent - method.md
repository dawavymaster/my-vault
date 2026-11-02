---
title: AnalyticsService:LogEconomyEvent — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnalyticsService/methods/AnalyticsService:LogEconomyEvent
owner: AnalyticsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnalyticsService.yaml
source_sha256: 6318b536d06d2e7c21550660d5c381680fdf72bf6ac76158c0eee2ef63f49123
member_sha256: 84238564499be3369c2ecdaf4f5cdfaeab0d9e138dfb61f22599bdc321f71218
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnalyticsService:LogEconomyEvent — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnalyticsService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#analyticsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnalyticsService:LogEconomyEvent(player: Player, flowType: AnalyticsEconomyFlowType, currencyType: string, amount: float, endingBalance: float, transactionType: string, itemSku: string, customFields: Dictionary = nil) -> ()
```

Logs an event used to track player actions related in experience.

Logs an event used to track player actions related in experience. For more
information, see
[Economy events](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/analytics/economy-events.md).

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user who triggered the event.

**flowType** — `AnalyticsEconomyFlowType` — [AnalyticsEconomyFlowType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnalyticsEconomyFlowType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Should specify the direction that currency is flowing using
[AnalyticsEconomyFlowType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnalyticsEconomyFlowType.md).

**currencyType** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the currency being added or removed, for example `"gold"`,
`"gems"`, or `"energy"`. Limited to 5 unique currency types per
experience.

**amount** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The amount of currency being added or removed. This value should
always be positive.

**endingBalance** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user's balance after the currency has been added or removed. This
value should always be greater than or equal to `0`.

**transactionType** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The type of transaction that occurred. While you're free to use any
transaction type, it's recommended to use the provided types from
[AnalyticsEconomyTransactionType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnalyticsEconomyTransactionType.md) such as `"IAP"` or
`"ContextualPurchase"` to enable future insights from Roblox tools and
charts.

Because this field type is a string, you'll need to pass the `Name`
value of the enum. For example
[Enum.AnalyticsEconomyTransactionType.IAP.Name](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AnalyticsEconomyTransactionType.md).

Limited to 20 unique types per experience.

**itemSku** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional SKU of the item or bundle being purchased. This is a unique
identifier for the item being purchased. Limited to 100 unique SKUs
per experience.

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
  "AnalyticsService-LogEconomyEvent-IAP"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#LogEconomyEvent) · [Exact member record](../../../Records/Members/8599f11b42dc0a3c3aee.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
