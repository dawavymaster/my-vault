---
title: SocialService:GetPartyAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SocialService/methods/SocialService:GetPartyAsync
owner: SocialService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SocialService.yaml
source_sha256: 574cd9b785d9d91e8688c0b7828cefe24475dc74083c43147d5b81b8284554a6
member_sha256: 2929edeb0a93b3d5fb991c1050779efb77f051260fbf40149c2255cb3bcb0916
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SocialService:GetPartyAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SocialService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#socialservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SocialService:GetPartyAsync(partyId: string) -> Array
```

Returns an array of dictionaries containing data for all members of the
specified party who are currently in the experience.

Returns an array of dictionaries containing data for all members
associated with the given `partyId`. The returned array reflects the
current state of the party across all active server instances within the
experience and it is ordered by the time each party member accepted the
party invite. This means the first element in the array is the earliest to
accept and the last is the most recent.

This method is useful for retrieving up-to-date information about all
party members currently in the experience and across different servers,
enabling coordinated group behavior such as teleportation, matchmaking, or
party-based gameplay logic.

Each dictionary in the returned array contains the following fields:

<table>
<thead>
  <tr>
    <th>Key</th>
    <th>Value Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <th><code>UserId</code></th>
    <td>number</td>
    <td>The player's <code>Class.Player.UserId</code> property.</td>
  </tr>
  <tr>
    <th><code>PlaceId</code></th>
    <td>number</td>
    <td>The <code>Class.DataModel.PlaceId</code> of the place the party member is currently in.</td>
  </tr>
  <tr>
    <th><code>JobId</code></th>
    <td>string</td>
    <td>The <code>Class.DataModel.JobId</code> of the server instance the user currently resides in.</td>
  </tr>
  <tr>
    <th><code>PrivateServerId</code></th>
    <td>string</td>
    <td>If applicable, the <code>Class.DataModel.PrivateServerId</code> when the party member is in a private or reserved server.</td>
  </tr>
  <tr>
    <th><code>ReservedServerAccessCode</code></th>
    <td>string</td>
    <td>If applicable, the access code for the reserved server that the user currently resides in. Useful for teleporting party members to each other using <code>Class.TeleportService:TeleportAsync()</code>.</td>
  </tr>
</tbody>
</table>

To test this service in your experience, use the
[Party Simulator](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/testing-modes.md) in
Roblox Studio or publish the experience and play it in the Roblox
application.

### Parameters

**partyId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The unique identifier of the party to retrieve member data for,
corresponding to a [Player.PartyId](../Player/PartyId%20-%20property.md) value.

### Returns

**Result 1** — `Array`

An array of dictionaries representing the members of the specified
party who are currently in the experience.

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
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SocialService-GetPartyAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SocialService#GetPartyAsync) · [Exact member record](../../../Records/Members/4cfe09a1188bf2733f89.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
