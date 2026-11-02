---
title: MarketplaceService.PromptRobloxSubscriptionPurchaseFinished — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/events/MarketplaceService.PromptRobloxSubscriptionPurchaseFinished
owner: MarketplaceService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: ba98ec62e9ed3d3f393114e46cb937fff7a8fdfc35eb2a6373ecbaf10aede97d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService.PromptRobloxSubscriptionPurchaseFinished — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService.PromptRobloxSubscriptionPurchaseFinished(user: Player, didTryPurchasing: boolean)
```

Fires when a purchase prompt for Roblox Plus is closed.

This event fires when a purchase prompt for Roblox Plus closes. For
example, when a user receives the purchase prompt and clicks **Cancel**,
or when they receive a success or error message and click **OK**.

Note that this event firing does **not** guarantee the subscription was
successfully processed. Listen to [Player.HasRobloxSubscription](../Player/HasRobloxSubscription%20-%20property.md) via
[Instance:GetPropertyChangedSignal()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) on the server to confirm a
subscription change before granting rewards.

#### See Also

- [PromptRobloxSubscriptionPurchase](PromptRobloxSubscriptionPurchase%20-%20method.md)
  to prompt a user to purchase Roblox Plus.
- [Player.HasRobloxSubscription](../Player/HasRobloxSubscription%20-%20property.md), which can be observed via
  [Instance:GetPropertyChangedSignal()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) to detect when a user's
  subscription status changes.

### Parameters

**user** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) who received the prompt.

**didTryPurchasing** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Whether the user attempted to purchase Roblox Plus.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "PromptExternalPurchase"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "MarketplaceService-PromptRobloxSubscriptionPurchaseFinished"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptRobloxSubscriptionPurchaseFinished) · [Exact member record](../../../Records/Members/1de1df93e1582a4cd337.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
