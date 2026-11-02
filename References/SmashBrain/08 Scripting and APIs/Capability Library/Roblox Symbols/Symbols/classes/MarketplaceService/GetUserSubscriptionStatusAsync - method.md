---
title: MarketplaceService:GetUserSubscriptionStatusAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:GetUserSubscriptionStatusAsync
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: f95e663ce9cbb70b08502ce1bd4d58e47ef0094b8a672679c29e5d5c4258b4fd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:GetUserSubscriptionStatusAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:GetUserSubscriptionStatusAsync(user: Player, subscriptionId: string) -> Dictionary
```

Returns a [table](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) that contains the subscription status of the
user for the given `subscriptionId`.

Returns a [table](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) that contains the subscription status of the
user for the given `subscriptionId`. The table contains the following
keys:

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
	  <td><code>IsSubscribed</code></td>
	  <td>boolean</td>
	  <td>True if the user's subscription is active.</td>
  </tr>
	<tr>
	  <td><code>IsRenewing</code></td>
	  <td>boolean</td>
	  <td>True if the user is set to renew this subscription after the current subscription period ends.</td>
  </tr>
  </tbody>
</table>

Note that `IsSubscribed` will be `true` only when a user has purchased the
subscription and the payment has been successfully processed. If the
payment for a user's initial subscription purchase is still processing or
has failed, `IsSubscribed` returns `false`. To understand when a user's
subscription status has changed, see the
[Players.UserSubscriptionStatusChanged](../Players/UserSubscriptionStatusChanged%20-%20event.md) event.

### Parameters

**user** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) object whose subscription status you want to check.

**subscriptionId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the subscription to check for.

### Returns

**Result 1** — `Dictionary`

A dictionary containing the user's subscription status described in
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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "MarketplaceService-GetUserSubscriptionStatusAsync1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#GetUserSubscriptionStatusAsync) · [Exact member record](../../../Records/Members/b17e788b47274be3e373.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
