---
title: MarketplaceService:GetUserSubscriptionDetailsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:GetUserSubscriptionDetailsAsync
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: 1bc125e816a827746030a490932e71543318d08532f26dad37901d02aee8fcbb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:GetUserSubscriptionDetailsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:GetUserSubscriptionDetailsAsync(user: Player, subscriptionId: string) -> Dictionary
```

Returns a table that contains the details of the user's subscription for a
given `subscriptionId`.

Returns a dictionary table containing the details of the user's
subscription for the given `subscriptionId`. The table contains the
following keys:

<table size="small">
	<thead>
	  <tr>
	    <th>Key</th>
	    <th>Type</th>
	    <th>Description</th>
	  </tr>
	</thead>
  <tbody>
	<tr>
	  <td><code>SubscriptionState</code></td>
	  <td><code>Enum.SubscriptionState</code></td>
	  <td>Current state of this particular subscription.</td>
  </tr>
	<tr>
	  <td><code>NextRenewTime</code></td>
	  <td><code>Datatype.DateTime</code></td>
	  <td>
      Renewal time for this current subscription. May be in the past if the subscription is in
      <code>Enum.SubscriptionState.SubscribedRenewalPaymentPending|SubscribedRenewalPaymentPending</code> state. This
      field is will be <code>nil</code> if the subscription will not renew, is <code>Enum.SubscriptionState.Expired|Expired</code>, or the user never subscribed.
    </td>
  </tr>
  <tr>
	  <td><code>ExpireTime</code></td>
	  <td><code>Datatype.DateTime</code></td>
	  <td>
      When this subscription expires. This field will be <code>nil</code>
      if the subscription is not cancelled or the user never subscribed.
    </td>
  </tr>
  <tr>
	  <td><code>ExpirationDetails</code></td>
	  <td><code>Library.table</code></td>
	  <td>
      Table containing the details of the subscription expiration. This
      field will be <code>nil</code> if the subscription is not in the
      <code>Enum.SubscriptionState.Expired|Expired</code> state. If populated, the table contains a <code>ExpirationReason</code> key of type <code>Enum.SubscriptionExpirationReason</code> describing why the subscription is expired.
    </td>
  </tr>
  </tbody>
</table>

Note that this method can only be called from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
[RunContext](../BaseScript/RunContext%20-%20property.md) of
[Server](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md). If you only need to determine the
`IsSubscribed` status of a user, it's recommended to use
[GetUserSubscriptionStatusAsync](GetUserSubscriptionStatusAsync%20-%20method.md)
as it is faster and more efficient for that particular purpose.

### Parameters

**user** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) object whose subscription details you want to
check.

**subscriptionId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the subscription to check.

### Returns

**Result 1** — `Dictionary`

A dictionary containing the user's subscription details described in
the following table.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Monetization"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#GetUserSubscriptionDetailsAsync) · [Exact member record](../../../Records/Members/ceb146aec4a29103039e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
