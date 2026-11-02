---
title: Players:GetCharacterAppearanceInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Players/methods/Players:GetCharacterAppearanceInfoAsync
owner: Players
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Players.yaml
source_sha256: c7a3719b9687885cd322b592f941378d666b7dac7e6ffa475567b60820526362
member_sha256: 7d14a5683c35449b4f4eafb8c2a4e6980e30ef70905a336ce9255f40777f81e1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Players:GetCharacterAppearanceInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Players.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#players) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Players:GetCharacterAppearanceInfoAsync(userId: User) -> Dictionary
```

Returns information about the character appearance of a given user.

This function returns information about a player's avatar on the Roblox
website in the form of a dictionary. It is not to be confused with
[GetCharacterAppearanceAsync](GetCharacterAppearanceAsync%20-%20method.md),
which actually loads the assets described by this method. You can use
[InsertService:LoadAsset()](../InsertService/LoadAsset%20-%20method.md) to load the assets that are used in the
player's avatar. The structure of the returned dictionary is as follows:

<table>
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Description</th>
		</tr>
	</thead>
  <tr>
    <td><code>assets</code></td>
    <td>table (see below)</td>
    <td>Describes the equipped assets (hats, body parts, etc)</td>
  </tr>
  <tr>
    <td><code>bodyColors</code></td>
    <td>table (see below)</td>
    <td>Describes the BrickColor values for each limb</td>
  </tr>
  <tr>
    <td><code>bodyColor3s</code></td>
    <td>table (see below)</td>
    <td>Describes the Color3 instance for each limb which may not match perfectly with bodyColors</td>
  </tr>
	<tr>
    <td><code>defaultPantsApplied</code></td>
    <td>bool</td>
    <td>Describes whether default pants are applied</td>
  </tr>
	<tr>
    <td><code>defaultShirtApplied</code></td>
    <td>bool</td>
    <td>Describes whether default shirt is applied</td>
  </tr>
  <tr>
    <td><code>emotes</code></td>
    <td>table (see below)</td>
    <td>Describes the equipped emote animations</td>
  </tr>
	<tr>
    <td><code>playerAvatarType</code></td>
    <td>string</td>
    <td>Either "R15" or "R6"</td>
  </tr>
	<tr>
    <td><code>scales</code></td>
    <td>table (see below)</td>
    <td>Describes various body scaling factors</td>
  </tr>
</table>

#### Assets Sub-Table

The `assets` table is an array of tables containing the following keys
that describe the assets currently equipped by the player:

<table>
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Description</th>
		</tr>
	</thead>
	<tr>
    <td><code>id</code></td>
    <td>number</td>
    <td>The asset ID of the equipped asset</td>
  </tr>
	<tr>
    <td><code>assetType</code></td>
    <td>table</td>
    <td>A table with <code>name</code> and <code>id</code> fields, each describing the kind of asset equipped ("Hat", "Face", etc.)</td>
  </tr>
	<tr>
    <td><code>name</code></td>
    <td>string</td>
    <td>The name of the equipped asset</td>
  </tr>
</table>

#### Scales Sub-Table

The `scales` table has the following keys, each a number corresponding to
one [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) scaling property: `bodyType`, `head`, `height`,
`proportion`, `depth`, `width`.

#### Body Colors Sub-Table

The `bodyColors` table has the following keys, each a number corresponding
to a [BrickColor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md) ID number which can be used with
[BrickColor.new(id)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/BrickColor.md): `leftArmColorId`, `torsoColorId`,
`rightArmColorId`, `headColorId`, `leftLegColorId`, `rightLegColorId`.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The \*_userId_ of the specified player.

### Returns

**Result 1** — `Dictionary`

A dictionary containing information about the character appearance of
a given user.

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
    "Players"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "example-return-dictionary"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Players#GetCharacterAppearanceInfoAsync) · [Exact member record](../../../Records/Members/df2a7de602c8ae4f9b14.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
