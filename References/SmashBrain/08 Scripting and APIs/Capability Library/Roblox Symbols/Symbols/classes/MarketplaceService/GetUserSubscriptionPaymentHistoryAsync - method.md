---
title: MarketplaceService:GetUserSubscriptionPaymentHistoryAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:GetUserSubscriptionPaymentHistoryAsync
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: a7820ed5ecfe57024a8eb3f57ed0e05a9d83736772e4b8eda742ac4eacaefc98
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:GetUserSubscriptionPaymentHistoryAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:GetUserSubscriptionPaymentHistoryAsync(user: Player, subscriptionId: string) -> Array
```

Returns an [Array](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) that contains up to one year of the
user's subscription payment history for the given `subscriptionId`.

Returns an [Array](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) that contains up to one year of the
user's subscription payment history for the given `subscriptionId`, sorted
from the most recent status to the least recent. You can only call this
method from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with [RunContext.Server](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md).

Each entry in the payment history [Array](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) contains the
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
	  <td><code>CycleStartTime</code></td>
	  <td><code>Datatype.DateTime</code></td>
	  <td><code>Datatype.DateTime</code> at the start of this particular subscription period.</td>
  </tr>
	<tr>
	  <td><code>CycleEndTime</code></td>
	  <td><code>Datatype.DateTime</code></td>
	  <td><code>Datatype.DateTime</code> at the end of this particular subscription period.</td>
  </tr>
  <tr>
	  <td><code>PaymentStatus</code></td>
	  <td><code>Enum.SubscriptionPaymentStatus</code></td>
	  <td><code>Enum.SubscriptionPaymentStatus.Paid</code> if the user paid for this particular subscription period.
    <code>Enum.SubscriptionPaymentStatus.Refunded</code> if the user refunded this particular subscription period.
    </td>
  </tr>
  </tbody>
</table>

#### Payment History Length

Only creators affiliated with the subscription product can access up to
**one year** worth of the user's subscription payment history.
Non-associated creators can only get the user's **current** subscription
payment status or an empty [Array](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) if the user has no active
subscription.

#### Grace Period

Subscription renewal payments can have some processing time. Payment
history doesn't return a table for this period. However, in order to
preserve a user's subscription experience during the processing period,
[GetUserSubscriptionStatusAsync](GetUserSubscriptionStatusAsync%20-%20method.md)
returns `IsSubscribed: true` for the given user. Don't grant durable items
or currency type subscription benefits to the user until after payment has
been confirmed for the current cycle.

For example, on August 31, 2023, User A's Subscription B is up for
renewal. On September 1, 2023, the payment has yet to be processed. If you
call
[GetUserSubscriptionPaymentHistoryAsync](GetUserSubscriptionPaymentHistoryAsync%20-%20method.md)
on September 1, 2023 on User A for Subscription B, the first entry of the
return value is:

<table size="small">
	<thead>
	  <tr>
	    <th>Key</th>
	    <th>Value</th>
	  </tr>
	</thead>
  <tbody>
	<tr>
	  <td><code>CycleStartTime</code></td>
	  <td>...</td>
  </tr>
	<tr>
	  <td><code>CycleEndTime</code></td>
	  <td>August 31, 2023</td>
  </tr>
  <tr>
	  <td><code>PaymentStatus</code></td>
	  <td><code>Enum.SubscriptionPaymentStatus.Paid</code></td>
  </tr>
  </tbody>
</table>

Note that since the user is within the grace period, the cycle they have
yet to pay for (September 1, 2023) does not appear in the return value at
all. This field only populates after the payment has been received and
processed.

At the same time,
[GetUserSubscriptionStatusAsync](GetUserSubscriptionStatusAsync%20-%20method.md)
returns the following result until the renewal payment process fails or
the user cancels:

<table size="small">
	<thead>
	  <tr>
	    <th>Key</th>
	    <th>Return</th>
	  </tr>
	</thead>
  <tbody>
	<tr>
	  <td><code>IsSubscribed</code></td>
	  <td>True</td>
  </tr>
	<tr>
	  <td><code>IsRenewing</code></td>
	  <td>True</td>
  </tr>
  </tbody>
</table>

### Parameters

**user** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) whose subscription payment history you want to
retrieve.

**subscriptionId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the subscription whose payment history you want to retrieve.

### Returns

**Result 1** — `Array`

An array of payment-history entries, ordered from most recent to least
recent, as described in the following table.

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
  "MarketplaceService-GetUserSubscriptionPaymentHistoryAsync1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#GetUserSubscriptionPaymentHistoryAsync) · [Exact member record](../../../Records/Members/3b83c17e66d6f0f02493.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
