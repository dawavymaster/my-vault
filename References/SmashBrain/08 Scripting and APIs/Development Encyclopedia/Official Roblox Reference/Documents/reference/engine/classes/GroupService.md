---
title: GroupService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GroupService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GroupService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GroupService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

GroupService is a service that allows developers to fetch information about a
Roblox group from within a game.


`GroupService` is a service that allows developers to fetch information about
a Roblox group from within a game.

Basic information on the group, including its name, description, owner, roles
and emblem can be fetched using [GroupService:GetGroupInfoAsync()](GroupService.md).
Lists of a group's allies and enemies can be fetched using
[GroupService:GetAlliesAsync()](GroupService.md) and
[GroupService:GetEnemiesAsync()](GroupService.md).

`GroupService` can also be used to fetch a list of groups a player is a member
of, using [GroupService:GetGroupsAsync()](GroupService.md). If you wish to verify if a
player is in a group, use the [Player:IsInGroupAsync()](Player.md) method rather
than [GroupService:GetGroupsAsync()](GroupService.md).

The service has a number of useful applications, such as detecting if a player
is an ally or enemy upon joining the game, or prompting a player to join a
group using the [GroupService:PromptJoinAsync()](GroupService.md) method.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["Group-Ally-Enemy-Checker"]

## Methods

### GroupService:GetAlliesAsync

Returns a [StandardPages](StandardPages.md) object including information on all of the
specified group's allies.


Returns a [StandardPages](StandardPages.md) object including information on all of the
specified group's allies.

This pages does not include a list of group IDs but instead a list of
group information tables, mirroring the format of those returned by
[GroupService:GetGroupInfoAsync()](GroupService.md). See below for the structure of
these tables.

```lua
group = {
    Name = "Knights of the Seventh Sanctum",
    Id = 377251,
    Owner = {
        Name = "Vilicus",
        Id = 23415609
    },
    EmblemUrl = "http://www.roblox.com/asset/?id=60428602",
    Description = "We fight alongside the balance to make sure no one becomes too powerful",
    Roles = {
        [1] = {
            Name = "Apprentice",
            Rank = 1
        },
        [2] = {
            Name = "Warrior",
            Rank = 2
        },
        [3] = {
            Name = "Earth Walker",
            Rank = 255
        }
    }
}
```

Note, as this function returns a [StandardPages](StandardPages.md) object rather than
an array, developers may wish to convert it to an array for ease of use
(see examples).

This function has a number of useful applications, including detecting if
a player is a member of an allied group.

For enemies, use [GroupService:GetEnemiesAsync()](GroupService.md).


**Code Samples:** ["GroupService-GetAlliesAsync1", "Group-Ally-Enemy-Checker"]

**Parameters**

- groupId (`int64`): The group's ID.


**Returns**

- result (`StandardPages`): A [StandardPages](StandardPages.md) object containing group information tables for
each of the specified group's allies.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Groups"]

### GroupService:GetEnemiesAsync

Returns a [StandardPages](StandardPages.md) object including information on all of the
specified group's enemies.


Returns a [StandardPages](StandardPages.md) object including information on all of the
specified group's enemies.

This pages does not include a list of group IDs but instead a list of
group information tables, mirroring the format of those returned by
[GroupService:GetGroupInfoAsync()](GroupService.md). See below for the structure of
these tables.

```lua
group = {
    Name = "Knights of the Seventh Sanctum",
    Id = 377251,
    Owner = {
        Name = "Vilicus",
        Id = 23415609
    },
    EmblemUrl = "http://www.roblox.com/asset/?id=60428602",
    Description = "We fight alongside the balance to make sure no one becomes too powerful",
    Roles = {
        [1] = {
            Name = "Apprentice",
            Rank = 1
        },
        [2] = {
            Name = "Warrior",
            Rank = 2
        },
        [3] = {
            Name = "Earth Walker",
            Rank = 255
        }
    }
}
```

Note, as this function returns a [StandardPages](StandardPages.md) object rather than
an array, developers may wish to convert it to an array for ease of use
(see examples).

This function has a number of useful applications, including detecting if
a player is a member of an enemy group.

For allies, use [GroupService:GetAlliesAsync()](GroupService.md).


**Code Samples:** ["GroupService-GetEnemiesAsync1", "Group-Ally-Enemy-Checker"]

**Parameters**

- groupId (`int64`): The group's ID.


**Returns**

- result (`StandardPages`): A [StandardPages](StandardPages.md) object containing group information tables for
each of the specified group's enemies.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Groups"]

### GroupService:GetGroupInfoAsync

Returns a table containing information about the given group.


Returns a table containing information about the given group.

The table returned is the same format as that returned in
[GroupService:GetAlliesAsync()](GroupService.md) and
[GroupService:GetEnemiesAsync()](GroupService.md). This format can be seen below.

```lua
group = {
    Name = "Knights of the Seventh Sanctum",
    Id = 377251,
    Owner = {
        Name = "Vilicus",
        Id = 23415609
    },
    EmblemUrl = "http://www.roblox.com/asset/?id=60428602",
    Description = "We fight alongside the balance to make sure no one becomes too powerful",
    Roles = {
        [1] = {
            Name = "Apprentice",
            Rank = 1
        },
        [2] = {
            Name = "Warrior",
            Rank = 2
        },
        [3] = {
            Name = "Earth Walker",
            Rank = 255
        }
    }
}
```

Note, if a group has no owner the Owner field will be set to `nil`.

This function has a number of useful applications, including loading the
latest description and logo of a group for display in a group base.


**Code Samples:** ["GroupService-GetGroupInfoAsync1", "Load-Group-Emblem"]

**Parameters**

- groupId (`int64`): The group ID of the group.


**Returns**

- result (`Variant`): A dictionary of information about the group.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Groups"]

### GroupService:GetGroupsAsync

Returns a list of tables containing information on all of the groups a
given player is a member of.


This function returns a list of tables containing information on all of
the groups a given [Player](Player.md) is a member of.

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

Note unlike [GroupService:GetAlliesAsync()](GroupService.md) and
[GroupService:GetEnemiesAsync()](GroupService.md), GetGroupsAsync returns a table
rather than a [StandardPages](StandardPages.md) object.


**Code Samples:** ["GetGroupsAsync"]

**Parameters**

- userId (`User`): The [Player.UserId](Player.md) of the user.


**Returns**

- result (`Array`): An array of dictionaries containing information on the group's the
[Player](Player.md) is a member of.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Groups"]

### GroupService:GetRolesInGroupAsync

Returns all roles held by the specified user in the specified group,
supporting multi-role group membership.


Returns a table describing all roles the specified user holds in the
specified group. In a multi-role world, a user may belong to more than one
role simultaneously.

The returned table has the following structure:

| Key      | Type    | Description                                                       |
| -------- | ------- | ----------------------------------------------------------------- |
| IsMember | boolean | `true` if the user is a member of the group                       |
| Roles    | array   | Array of role tables (empty if not a member or no non-base roles) |

Each entry in the `Roles` array has the following structure:

| Key  | Type    | Description              |
| ---- | ------- | ------------------------ |
| Id   | integer | Unique role ID           |
| Name | string  | Display name of the role |
| Rank | integer | Rank value (0–255)       |

The `Roles` array is ordered from the highest role to the lowest role.
Only public roles are included. A role's `Rank` value is retained for
backwards compatibility, but does not determine its position in the role
hierarchy. Use the stable `Id` to identify a role.

This method supersedes [Player:GetRankInGroupAsync()](Player.md) and
[Player:GetRoleInGroupAsync()](Player.md), which return only the member's
highest public role.

This call may not yield the most up-to-date information. Results are
cached per user and group, so multiple calls with the same `userId` and
`groupId` may yield the same result until the cache expires. The caching
behavior is on a per-peer basis: a server does not share the same cache as
a client.

When a player joins a group in-experience due to a call to
[GroupService:PromptJoinAsync()](GroupService.md), any cached result for that player
and group will be cleared on the client where the prompt was shown.


**Code Samples:** ["GroupService-GetRolesInGroupAsync"]

**Parameters**

- userId (`User`): The user's ID.


- groupId (`int64`): The group's ID.


**Returns**

- result (`Variant`): A table with two fields: `IsMember` (boolean) and `Roles` (array of
public role tables). Each role table contains `Id` (integer), `Name`
(string), and `Rank` (integer). The array is ordered from highest to
lowest role.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Groups"]

### GroupService:PromptJoinAsync

Prompts the local [Player](Player.md) to join a specified Roblox group via a
native modal.


`PromptJoinAsync()` displays a prompt to the local player through which
they may join the specified Roblox group. The group must exist and the
player must meet the eligibility criteria to join. If the player is
ineligible, this method will return [GroupMembershipStatus.None](../enums/GroupMembershipStatus.md).

Note that you can use [Player:IsInGroupAsync()](Player.md) to check the
player's current membership status before calling this method.

If the player successfully joins, any cached results from
[GroupService:GetRolesInGroupAsync()](GroupService.md),
[Player:GetRankInGroupAsync()](Player.md), and
[Player:GetRoleInGroupAsync()](Player.md) for that player and group will be
cleared on the client where the prompt was shown.


**Code Samples:** ["GroupService-PromptJoinAsync1"]

**Parameters**

- groupId (`int64`): ID of the group to prompt the player to join. This must be a valid
group ID.


**Returns**

- result (`GroupMembershipStatus`): [GroupMembershipStatus](../enums/GroupMembershipStatus.md) indicating the player's group membership
status after the prompt is closed. If the player closes the prompt
without joining, this will return [GroupMembershipStatus.None](../enums/GroupMembershipStatus.md) or
their previous status if they were already a member.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Groups"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#groupservice) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
