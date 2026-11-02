---
title: Player:GetFriendsOnlineAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Player/methods/Player:GetFriendsOnlineAsync
owner: Player
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Player.yaml
source_sha256: dae0d1a8e201b3469af11dc317e077b3e08a45245ac7ceb20b777d96c1e7e5f9
member_sha256: 5dd804d99e4423879eb9c82e7f8bb4976e0694df1cfe6eafd4705950354db135
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Player:GetFriendsOnlineAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#player) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Player:GetFriendsOnlineAsync(maxFriends: int = 200) -> Array
```

Returns a dictionary of online friends.

This function returns a dictionary array of online friends, using a 30
second cache. In the returned array, some fields are only present for
certain location types; for example, `PlaceId` won't be present when
`LocationType` is `0` (mobile website).

<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Type</th>
            <th>Description</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>VisitorId</code></td>
            <td>number</td>
            <td>The <code>Class.Player.UserId|UserId</code> of the friend.</td>
        </tr>
        <tr>
            <td><code>UserName</code></td>
            <td>string</td>
            <td>The username of the friend.</td>
        </tr>
        <tr>
            <td><code>DisplayName</code></td>
            <td>string</td>
            <td>The <code>Class.Player.DisplayName|DisplayName</code> of the friend.</td>
        </tr>
        <tr>
            <td><code>LastOnline</code></td>
            <td>string</td>
            <td>When the friend was last online.</td>
        </tr>
        <tr>
            <td><code>IsOnline</code></td>
            <td>boolean</td>
            <td>If the friend is currently online.</td>
        </tr>
        <tr>
            <td><code>LastLocation</code></td>
            <td>string</td>
            <td>The name of the friend's current location.</td>
        </tr>
        <tr>
            <td><code>PlaceId</code></td>
            <td>number</td>
            <td>The place ID of the friend's last location.</td>
        </tr>
        <tr>
            <td><code>GameId</code></td>
            <td>string</td>
            <td>The <code>Class.DataModel.JobId</code> of the friend's last location.</td>
        </tr>
        <tr>
            <td><code>LocationType</code></td>
            <td>number</td>
            <td>The location type of the friend's last location.</td>
        </tr>
    </tbody>
</table>

### Parameters

**maxFriends** — `int`

Default field: `200`.

The maximum number of online friends to return.

### Returns

**Result 1** — `Array`

A dictionary of online friends (see the table above).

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
    "Players",
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "how-to-get-a-list-of-online-friends"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Player.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Player#GetFriendsOnlineAsync) · [Exact member record](../../../Records/Members/3d073d6ef476521a467d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
