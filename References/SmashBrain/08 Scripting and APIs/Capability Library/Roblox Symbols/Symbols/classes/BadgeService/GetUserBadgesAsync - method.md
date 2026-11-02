---
title: BadgeService:GetUserBadgesAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BadgeService/methods/BadgeService:GetUserBadgesAsync
owner: BadgeService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BadgeService.yaml
source_sha256: 33591430f4cbf91fd86f66552cf386ea8533f22183502aa4ed26a4cd1bc32f0a
member_sha256: a5b9e02145e87302d3763ae99496ffdb7dae480aa7870d5ac23a476ce114a0d7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BadgeService:GetUserBadgesAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BadgeService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#badgeservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BadgeService:GetUserBadgesAsync(userId: User, badgeIds: Array) -> Array
```

Checks a list of badge IDs against a [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) and returns, for each
badge the player owns, its ID and the date it was awarded.

Checks a list of badge IDs against a [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) and returns, for each
badge the player owns, a dictionary containing the badge's ID and the date
it was awarded. This method supports batches of up to 100 badges; use
[BadgeService:UserHasBadgeAsync()](UserHasBadgeAsync%20-%20method.md) for single badge lookups.

Each entry in the returned list is a dictionary with the following fields:

<table>
	<thead>
		<tr>
			<th>Key</th>
			<th>Type</th>
			<th>Description</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td><code>BadgeId</code></td>
			<td>int64</td>
			<td>The ID of the owned badge.</td>
		</tr>
		<tr>
			<td><code>AwardedDate</code></td>
			<td>DateTime</td>
			<td>The date and time the badge was awarded to the user.</td>
		</tr>
	</tbody>
</table>

When called from a server script, any [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) can be used. If the
user with the target [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) has not recently been in the server,
only badge IDs that are associated with the requesting experience will be
checked, and any badge IDs that are not associated with the requesting
experience will not be included in the response (as if they were not
owned).

For users that have recently been in the server, any badges for any
experiences can be queried, no matter who created the badge or which
experience it is used for.

In a client script (a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) or a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
[RunContext](../BaseScript/RunContext%20-%20property.md) of [RunContext.Client](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md)),
only the [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) of the local user whose client is running the
script can be used.

Rate limit is `10 + 5 * [number of players]` per minute in each server.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) of the player to check for ownership of the
specified badges.

**badgeIds** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The list of IDs of the badges to check ownership of. Maximum length
of 100.

### Returns

**Result 1** — `Array`

A list of dictionaries, one for each badge the given user owns out of
the provided badge IDs. Each dictionary contains a `BadgeId` and an
`AwardedDate`. Empty if none of the provided badges are owned by the
given user. Not guaranteed to be in the same order as the input list.
Some badge IDs may be omitted if the user with the target
[User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) has not recently been in the server and the badge IDs
are not associated with the requesting experience.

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
    "AssetManagement"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "badges---getting-earned-badges"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BadgeService#GetUserBadgesAsync) · [Exact member record](../../../Records/Members/cd698139396848172f29.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
