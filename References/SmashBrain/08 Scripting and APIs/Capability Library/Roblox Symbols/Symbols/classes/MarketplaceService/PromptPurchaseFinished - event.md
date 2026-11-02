---
title: MarketplaceService.PromptPurchaseFinished — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/events/MarketplaceService.PromptPurchaseFinished
owner: MarketplaceService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: 65b74bd8816fa74a1f7137c83d8e6a06f5f5bfe512e0f537294b535ddcbba208
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService.PromptPurchaseFinished — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService.PromptPurchaseFinished(player: Instance, assetId: int64, isPurchased: boolean)
```

Fires when a purchase prompt for an affiliate gear sale or other asset is
closed. Does **not** fire for developer product or pass prompts.

This event fires when a purchase prompt for an affiliate gear sale or
other asset closes. For example, when a user receives the purchase prompt
and clicks **Cancel**, or when they receive a success or error message and
click **OK**.

This event does not fire for
[developer product](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/developer-products.md)
or [pass](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/passes.md) prompts.

#### See Also

- [PromptGamePassPurchaseFinished](PromptGamePassPurchaseFinished%20-%20event.md)
  to prompt a user to purchase a pass.
- [PromptProductPurchaseFinished](PromptProductPurchaseFinished%20-%20event.md)
  to prompt a user to purchase a developer product.
- For more information on saving and replicating user data like purchases
  and progress, see
  [Implementing player data and purchases](https://devforum.roblox.com/t/implementing-player-data-and-purchasing-systems/2839941).

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) who received the prompt.

**assetId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset ID of the item shown in the prompt.

**isPurchased** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Indicates if the user pressed **OK** (true), **Cancel** (false) on the
purchase prompt, or if the purchase prompt errored (false).

This might not accurately reflect if the purchase itself has been
successfully processed.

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
  "MarketplaceService-PromptPurchaseFinished1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PromptPurchaseFinished) · [Exact member record](../../../Records/Members/03676f999ac701efd7b7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
