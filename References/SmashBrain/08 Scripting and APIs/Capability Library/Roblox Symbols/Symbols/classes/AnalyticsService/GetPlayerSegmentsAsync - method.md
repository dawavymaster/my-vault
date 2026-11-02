---
title: AnalyticsService:GetPlayerSegmentsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnalyticsService/methods/AnalyticsService:GetPlayerSegmentsAsync
owner: AnalyticsService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnalyticsService.yaml
source_sha256: 6318b536d06d2e7c21550660d5c381680fdf72bf6ac76158c0eee2ef63f49123
member_sha256: 791c64869c198e81261f94a019857da34d3983f3c9770f2e33ba5f97857814c5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnalyticsService:GetPlayerSegmentsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnalyticsService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#analyticsservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnalyticsService:GetPlayerSegmentsAsync(player: Player) -> Dictionary
```

Returns coarse player segment buckets for the current experience.

This server-only method returns coarse segment buckets for a player in the
current experience. Use these buckets at runtime to personalize content or
gate features for specific player groups. If a cached result is not
already available, the method may yield while the engine fetches the
segment data. Successfully fetched results are cached per player for the
lifetime of the server session.

If segment data is unavailable, this method does not throw. Instead, it
returns `HasData = false` and all enum fields are set to `Unknown`.

This method throws only when called from the client or when the `player`
argument is invalid.

The returned dictionary has the following structure:

<table>
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Description</th>
		</tr>
	</thead>
	<tr>
		<td><code>HasData</code></td>
		<td>bool</td>
		<td>Whether segment data was successfully retrieved for the player.</td>
	</tr>
	<tr>
		<td><code>ActivePayerStatus</code></td>
		<td><code>Enum.ActivePayerStatus</code></td>
		<td>The player's current payer status bucket for this experience.</td>
	</tr>
	<tr>
		<td><code>WhenUserFirstPlayed</code></td>
		<td><code>Enum.WhenUserFirstPlayed</code></td>
		<td>When the player first played this experience, represented as a bucket.</td>
	</tr>
	<tr>
		<td><code>PlatformSpenderStatus</code></td>
		<td><code>Enum.PlayerPlatformSpenderStatus</code></td>
		<td>The player's platform-wide spender status bucket, including whether the player falls outside the active spender bucket.</td>
	</tr>
	<tr>
		<td><code>ExperienceActivationStatus</code></td>
		<td><code>Enum.ExperienceActivationStatus</code></td>
		<td>Whether the player is new, active, lapsed, or reactivated in this experience, based on the last 30 days.</td>
	</tr>
	<tr>
		<td><code>EngagementLevel</code></td>
		<td><code>Enum.EngagementLevel</code></td>
		<td>How many days the player played this experience in the last 7 days, represented as a bucket.</td>
	</tr>
	<tr>
		<td><code>PlatformActivationStatus</code></td>
		<td><code>Enum.PlayerPlatformActivationStatus</code></td>
		<td>Whether the player is new, active, lapsed, or reactivated on Roblox, based on the last 60 days.</td>
	</tr>
	<tr>
		<td><code>UserNewReturningStatus</code></td>
		<td><code>Enum.UserNewReturningStatus</code></td>
		<td>Whether the player is new to this experience or has played it before.</td>
	</tr>
	<tr>
		<td><code>UserAcquisitionSource</code></td>
		<td><code>Enum.UserAcquisitionSource</code></td>
		<td>How the player first found this experience.</td>
	</tr>
</table>

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player whose segment buckets should be returned.

### Returns

**Result 1** — `Dictionary`

A dictionary containing coarse player segment buckets for the current
experience.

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
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AnalyticsService-GetPlayerSegmentsAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnalyticsService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService#GetPlayerSegmentsAsync) · [Exact member record](../../../Records/Members/15a7f0c5a6fce7313c1a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
