---
title: GroupService:GetGroupsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GroupService/methods/GroupService:GetGroupsAsync
owner: GroupService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GroupService.yaml
source_sha256: 2f281695005cad04452b33ad28af82aa0453869b6d2d0ec599326bc96b0c80cd
member_sha256: c0e1341bd38889ac2cd7bfb96b024230668115e8ec2c5cd642305dc7ac0c7035
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GroupService:GetGroupsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GroupService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#groupservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GroupService:GetGroupsAsync(userId: User) -> Array
```

Returns a list of tables containing information on all of the groups a
given player is a member of.

This function returns a list of tables containing information on all of
the groups a given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) is a member of.

The list returned will include an entry for every group the player is a
member of. These entries are tables with the following fields.

<table>
	<thead>
		<tr>
			<th>Name</th>
			<th>Description</th>
		</tr>
	</thead>
	<tbody>
<tr>
  <td><b>Name</b></td>
  <td>The group's name</td>
</tr> 
<tr>
  <td><b>Id</b></td>
  <td>The group ID</td>
</tr>
<tr>
  <td><b>EmblemUrl</b></td>
  <td>An asset url linking to the group's thumbnail (for example: http://www.roblox.com/asset/?id=276165514)</td>
</tr>
<tr>
  <td><b>EmblemId</b></td>
  <td>The assetId of the emblem, the same which is used in the EmblemUrl</td>
</tr>
<tr>
  <td><b>Rank</b> <i>(deprecated)</i></td>
  <td>The rankId the player has. Deprecated: players may now hold more than one role in a group. Use <code>Class.GroupService:GetRolesInGroupAsync()</code> instead.</td>
</tr>
<tr>
  <td><b>Role</b> <i>(deprecated)</i></td>
  <td>The name of the player's group rank. Deprecated: players may now hold more than one role in a group. Use <code>Class.GroupService:GetRolesInGroupAsync()</code> instead.</td>
</tr>
<tr>
  <td><b>IsPrimary</b></td>
  <td>A boolean indicating if this is the player's primary group</td>
</tr>
<tr>
  <td><b>IsInClan</b> <i>(deprecated)</i></td>
  <td>Always <code>false</code>. Deprecated: the Clans feature has been sunset.</td>
</tr>
</tbody>
</table>

Note unlike [GroupService:GetAlliesAsync()](GetAlliesAsync%20-%20method.md) and
[GroupService:GetEnemiesAsync()](GetEnemiesAsync%20-%20method.md), GetGroupsAsync returns a table
rather than a [StandardPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StandardPages.md) object.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player.UserId](../Player/UserId%20-%20property.md) of the user.

### Returns

**Result 1** — `Array`

An array of dictionaries containing information on the group's the
[Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) is a member of.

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
    "Groups"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GetGroupsAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GroupService#GetGroupsAsync) · [Exact member record](../../../Records/Members/4fe27e4392e125af377e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
