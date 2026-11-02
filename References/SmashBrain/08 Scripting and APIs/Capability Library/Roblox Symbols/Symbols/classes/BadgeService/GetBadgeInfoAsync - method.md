---
title: BadgeService:GetBadgeInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BadgeService/methods/BadgeService:GetBadgeInfoAsync
owner: BadgeService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BadgeService.yaml
source_sha256: 33591430f4cbf91fd86f66552cf386ea8533f22183502aa4ed26a4cd1bc32f0a
member_sha256: 788c1de1df6ca58c4eecd80c83c648c824aea4d8ca1284fbed8564766a310e99
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BadgeService:GetBadgeInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BadgeService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#badgeservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BadgeService:GetBadgeInfoAsync(badgeId: int64) -> Dictionary
```

Fetch information about a badge given its ID.

This method fetches information about a badge given its ID and returns a
dictionary with the following fields:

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
			<td><code>Name</code></td>
			<td>string</td>
			<td>The name of the badge.</td>
		</tr>
		<tr>
			<td><code>Description</code></td>
			<td>string</td>
			<td>The description of the badge.</td>
		</tr>
		<tr>
			<td><code>IconImageId</code></td>
			<td>int64</td>
			<td>The asset ID of the image for the badge.</td>
		</tr>
		<tr>
			<td><code>IsEnabled</code></td>
			<td>boolean</td>
			<td>Indicates whether the badge is available to be awarded.</td>
		</tr>
		<tr>
			<td><code>AwardCount</code></td>
			<td>int64</td>
			<td>The total number of times the badge has been awarded.</td>
		</tr>
		<tr>
			<td><code>PastDayAwardCount</code></td>
			<td>int64</td>
			<td>The number of times the badge was awarded in the past day.</td>
		</tr>
		<tr>
			<td><code>Rarity</code></td>
			<td>number</td>
			<td>The rarity of the badge as a value from 0.0 (0%) to 1.0 (100%), representing the percentage of players who earned the badge in the past day.</td>
		</tr>
	</tbody>
</table>

This method takes a brief moment to load the information from Roblox;
repeated calls will cache for a short duration.

### Parameters

**badgeId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The badge ID of the badge whose information should be fetched.

### Returns

**Result 1** — `Dictionary`

A dictionary of information about the specified badge.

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
  "getbadgeinfoasync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BadgeService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BadgeService#GetBadgeInfoAsync) · [Exact member record](../../../Records/Members/9a93ca5cc03e866770c4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
