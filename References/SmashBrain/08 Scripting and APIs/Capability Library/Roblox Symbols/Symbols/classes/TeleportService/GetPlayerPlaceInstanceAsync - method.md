---
title: TeleportService:GetPlayerPlaceInstanceAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportService/methods/TeleportService:GetPlayerPlaceInstanceAsync
owner: TeleportService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportService.yaml
source_sha256: fdacac99effcc96d2b524aa9a7773827b4bdc64caa3255dcfd380d004f44eb97
member_sha256: 1d77ccb7d5095b54d7879a1ec3d60563df252659e619f0c2dd26d24c3fa9ca74
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportService:GetPlayerPlaceInstanceAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportService:GetPlayerPlaceInstanceAsync(userId: User) -> Tuple
```

Returns the [PlaceId](../DataModel/PlaceId%20-%20property.md) and
[JobId](../DataModel/JobId%20-%20property.md) of the server the user with the given
[UserId](../Player/UserId%20-%20property.md) is in provided it is in the same game as the
current place.

This function returns the [PlaceId](../DataModel/PlaceId%20-%20property.md) and
[JobId](../DataModel/JobId%20-%20property.md) of the server the user with the given
[UserId](../Player/UserId%20-%20property.md) is in, provided it is in the same game as the
current place.

Then, [TeleportService:TeleportToPlaceInstance()](TeleportToPlaceInstance%20-%20method.md) can be called with
this information to allow a user to join the target user's server.

Upon a successful lookup, the function returns the following values:

<table>
	<thead>
		<tr>
			<th>#</th>
			<th>Name</th>
			<th>Type</th>
			<th>Description</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td><b>1</b></td>
   			<td> currentInstance</td>
			<td>bool</td>
			<td>A bool indicating if the user was found in the current instance</td>
		</tr>
		<tr>
			<td><b>2</b></td>
   			<td>error</td>
			<td>string</td>
			<td>An error message in the event of the lookup failing</td>
		</tr>
		<tr>
			<td><b>3</b></td>
   			<td>placeId</td>
			<td>int64</td>
			<td>The PlaceId of the server the user is in</td>
		</tr>
		<tr>
			<td><b>4</b></td>
   			<td>instanceId</td>
			<td>string</td>
			<td>The JobId of the server the user is in</td>
		</tr>
	</tbody>
</table>

If there is a problem during lookup, such as the user being offline, an
error is thrown. It is recommended that you wrap calls to this function in
`pcall`.

#### Limitations

You should be aware of the following limitations when using this function:

- This function can only be called by the server.
- This function may fail to return the correct information if the user is
  teleporting.
- It is possible for this function to throw an error, hence developers
  should wrap it in a [LuaGlobals.pcall()](../../globals/Luau%20globals/pcall%20-%20function.md) (see example below)
- As this function returns the JobId of the server and not the access code
  returned by [TeleportService:ReserveServerAsync()](ReserveServerAsync%20-%20method.md), the ID
  returned is not appropriate for use with reserved servers.

#### Studio Limitation

Note that this service does not work during playtesting in Roblox Studio;
to test aspects of your experience using it, you must publish the
experience and play it in the Roblox application.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player.UserId](../Player/UserId%20-%20property.md) of the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md).

### Returns

**Result 1** — `Tuple`

See the table above.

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
    "Teleport"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "following-a-player-in-a-universe"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportService#GetPlayerPlaceInstanceAsync) · [Exact member record](../../../Records/Members/942e7d3947d617823016.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
