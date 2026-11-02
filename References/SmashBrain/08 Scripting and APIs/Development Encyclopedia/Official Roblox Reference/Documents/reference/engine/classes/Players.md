---
title: Players — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Players.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Players

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service that contains presently connected [Player](Player.md) objects.


The [Players](Players.md) service contains [Player](Player.md) objects for presently
connected clients to a Roblox server. It also contains information about a
place's configuration. It can fetch information about players not connected to
the server, such as character appearances, friends, and avatar thumbnail.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Properties

### Players.BanningEnabled

Enables or disables the three [Players](Players.md) methods
([BanAsync()](Players.md),
[UnbanAsync()](Players.md), and
[GetBanHistoryAsync()](https://create.roblox.com/docs/reference/engine/classes/Players.md%29) that constitute
the ban API. This property cannot be set through developer-facing Luau and
must be set in Studio through the Players properties window.


Enables or disables the three [Players](Players.md) methods
([BanAsync()](Players.md),
[UnbanAsync()](Players.md), and
[GetBanHistoryAsync()](https://create.roblox.com/docs/reference/engine/classes/Players.md%29) that constitute
the ban API. This property cannot be set through developer-facing Luau and
must be set in Studio through the Players properties window.


**Type:** boolean

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### Players.BubbleChat

Indicates whether or not bubble chat is enabled. It is set with the
[Players:SetChatStyle()](Players.md) method.


This property indicates whether or not bubble chat is enabled. It is set
with the [Players:SetChatStyle()](Players.md) method using the [ChatStyle](../enums/ChatStyle.md)
enum.

When this chat mode is enabled, the experience displays chats in the chat
user interface at the top-left corner of the screen.

There are two other chat modes, [Players.ClassicChat](Players.md) and a chat
mode where both classic and bubble chat are enabled.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat", "Players"]

### Players.CharacterAutoLoads

Indicates whether [characters](Player.md) will respawn
automatically.


This property indicates whether [characters](Player.md) will
respawn automatically. The default value is true.

If this property is disabled (false), player
[characters](Player.md) will not spawn until the
[Player:LoadCharacterAsync()](Player.md) function is called for each
[Player](Player.md), including when players join the experience.

This can be useful in experiences where players have finite lives, such as
competitive experiences in which players do not respawn until a round
ends.


**Code Samples:** ["player-respawn-timer"]

**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### Players.ClassicChat

Indicates whether or not classic chat is enabled; set by the
[Players:SetChatStyle()](Players.md) method.


Indicates whether or not classic chat is enabled. This property is set by
the [Players:SetChatStyle()](Players.md) method using the [ChatStyle](../enums/ChatStyle.md) enum.

When this chat mode is enabled, the experience displays chats in a bubble
above the sender's head.

There are two other chat modes, [Players.BubbleChat](Players.md) and a chat mode
where both classic and bubble chat are enabled.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat", "Players"]

### Players.LocalPlayer

The [Player](Player.md) that the [LocalScript](LocalScript.md) is running for.


This read-only property refers to the [Player](Player.md) whose client is
running the experience.

This property is only defined for [LocalScripts](LocalScript.md) and
[ModuleScripts](ModuleScript.md) required by them, since they run on the
client. For the server, on which [Script](Script.md) objects run their code,
this property is `nil`.


**Type:** Player

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### Players.localPlayer

**Type:** Player

**Tags:** ["Hidden", "ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.Players.LocalPlayer` which
should be used instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### Players.MaxPlayers

The maximum number of players that can be in a server.


This property determines the maximum number of players that can be in a
server. This property can only be set through a specific place's settings
on the [Creator Dashboard](https://create.roblox.com/dashboard/creations).


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### Players.NumPlayers

Returns the number of people in the server at the current time.


This property indicates the number of people in the server at the current
time. It is read only. Meaning it cannot be written to, only read.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item is deprecated. Instead, of using this item, you should count the
number of players returned by `Class.Players:GetPlayers()`.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### Players.numPlayers

Returns the number of people in the server at the current time.


This property indicates the number of people in the server at the current
time. It is read only. Meaning it cannot be written to, only read.


**Type:** int

**Tags:** ["Hidden", "ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is a deprecated variant of `Class.Players.NumPlayers` which
has also been deprecated. Neither property should be used in new work.
Instead, you should count the number of players returned by
`Class.Players:GetPlayers()`.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### Players.PreferredPlayers

The preferred number of players for a server.


This property indicates the number of players to which Roblox's matchmaker
will fill servers. This number will be less than the maximum number of
players ([Players.MaxPlayers](https://create.roblox.com/docs/reference/engine/classes/Players.md%29) supported by the experience.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Players"]

### Players.RespawnTime

Controls the amount of time taken for a players character to respawn.


This property controls the time, in seconds, it takes for a player to
respawn when [Players.CharacterAutoLoads](Players.md) is true. It defaults to
5.0 seconds.

This is useful when you want to change how long it takes to respawn based
on the type of your experience but don't want to handle spawning players
individually.

Although this property can be set from within a [Script](Script.md), you can
more easily set it directly on the [Players](Players.md) object in Studio's
[Explorer](../../../studio/explorer.md) window.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### Players.UseStrafingAnimations

Determines whether R15 character models play directional strafing and
backpedaling animations instead of always turning to face their direction
of movement.


When enabled, R15 character [Humanoids](Humanoid.md) play directional
locomotion animations, strafing sideways and backpedaling while keeping
their current facing direction instead of rotating to face whichever
direction they move. When disabled, characters turn to face their
direction of movement. Defaults to `false`.

This property cannot be set through developer-facing Luau and must be set
in Studio through the [Players](Players.md) properties window.


**Type:** boolean

**Tags:** ["NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

## Methods

### Players:BanAsync

Bans users from your experience, with options to specify duration, reason,
whether the ban applies to the entire universe or just the current place,
and more. This method is enabled and disabled by the
[Players.BanningEnabled](Players.md) property, which you can toggle in Studio.


The [Players:BanAsync()](Players.md) method allows you to easily ban users who
violate your experience's guidelines. You can specify the ban duration,
enable the ban to propagate to suspected alternate accounts, enable the
ban to temporarily block the banned user's device from rejoining the
experience, and provide a message to the banned user in accordance with
the [Usage Guidelines](../../../players/index.md#ban-users). You should
also post your experience rules somewhere accessible to all users and
provide a way for them to appeal. This method is enabled and disabled by
the [Players.BanningEnabled](Players.md) property, which you can toggle in
Studio.

#### Banning and Messaging

Banned users will be immediately evicted and prevented from rejoining your
experiences. They will be presented with an error modal displaying the
time left on their ban and your `DisplayReason`. Roblox's backend systems
will evict players across all servers from the place(s) that you specify.
`DisplayReason` can have a maximum length of 400 characters and is subject
to a text filter. For more information on acceptable modal text, see
[ban messaging](../../../players/index.md#message-guidelines).

#### Places and Universe

By default, bans extend to any place within that universe. To limit the
ban to only the place from which this API is called, configure
`ApplyToUniverse` to `false`. However, if a user is banned in the start
place of the universe, it effectively results in the user being excluded
from the entirety of the universe, irrespective of whether a universal ban
is in place or not.

#### Alternative Accounts

Users often play under multiple different accounts, known as alternate
accounts, which are sometimes used to circumvent account bans. To help you
keep banned users out, the default behavior of this API will propagate all
bans from the source account you banned to any of their suspected
alternate accounts. You can turn off ban propagations to alternate
accounts by configuring `ExcludeAltAccounts` to `true`.

#### Device Blocks

To help address disruptive users who circumvent alternate account
detection, set `ApplyDeviceBlock` to `true`. This blocks the banned user's
device from rejoining the experience for 24 hours after the ban is
applied.

#### Ban Duration

Not all transgressions are the same, so not all bans should be the same
length. This API lets you configure the duration of the ban, in seconds,
with the `Duration` field. To specify a permanent ban, set the field to
`-1`. You may also want to dynamically configure the ban duration based on
the user's ban history, which you can query for using
[Players:GetBanHistoryAsync()](Players.md). For example, you may want to
consider the number of bans, the duration of previous bans, or build logic
off of the notes you save under `PrivateReason` which can be up to 1000
characters and are not text filtered. `PrivateReason` notes are never
shared with the client and can be considered safe from attackers.

#### Errors and Throttling

This method invokes an HTTP call to backend services which are subject to
throttling and may fail. If you're calling this API with more than one
[UserId](Player.md), this method will attempt to make the HTTP
call for each ID. It will then aggregate any error messages and join them
as a comma separated list. For example, if this method is invoked for five
users and requests for those with [UserIds](Player.md) 2 and 4
fail, the following error message appears:

`HTTP failure for UserId 2: Timedout, HTTP 504 (Service unavailable) failure for UserId 4: Service exception`

The message will always include `failure for UserId {}` if it is an HTTP
error.

#### Client-Side Requirement

Because of the risks associated with banning users, this method may only
be called on the backend experience server (client-side calls will result
in an error). You may test this API in Studio, during
[collaborative](../../../projects/collaboration.md) creation, or in a
[team test](../../../studio/testing-modes.md#collaborative-testing), but
the bans will not apply to production.

This API uses the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). You
will be able to utilize these APIs to manage your bans in third party
applications.


**Code Samples:** ["Players-Ban"]

**Parameters**

- config (`Dictionary`): - `UserIds` (required; array) — Array of [UserIds](Player.md)
  of players to be banned. Max size is `50`.

- `ApplyToUniverse` (optional; boolean) — Whether ban propagates to
  all places within the experience universe. Default is `true`.

- `Duration` (required; integer) — Duration of the ban, in seconds.
  Permanent bans should have a value of `-1`. `0` and all other
  negative values are invalid.

- `DisplayReason` (required; string) — The message that will be
  displayed to users when they attempt to and fail to join an
  experience. Maximum string length is `400`.

- `PrivateReason` (required; string) — Internal messaging that will be
  returned when querying the user's ban history. Maximum string length
  is `1000`.

- `ExcludeAltAccounts` (optional; boolean) — When `true`, Roblox does
  not attempt to ban alternate accounts. Default is `false`.

- `ApplyDeviceBlock` (optional; boolean) — When `true`, Roblox will
  block banned users' devices from rejoining the experience for 24
  hours after the ban is applied. Default is `false`. The block can be
  overridden by unbanning a user via a call to
  [Players:UnbanAsync()](Players.md). Note that unbanning a user through any
  other method will not lift the device block.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players", "Consequences"]

### Players:Chat

Makes the local player chat the given message.


This function makes the local player chat the given message. Since this
item is protected, attempting to use it in a [Script](Script.md) or
[LocalScript](LocalScript.md) will cause an error.

Instead, when creating a custom chat system, or a system that needs access
to the chat, you can use the [Chat](Chat.md) service's [Chat:Chat()](Chat.md)
function instead.


**Code Samples:** ["Players-Chat1"]

**Parameters**

- message (`string`): The message chatted.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:CreateHumanoidModelFromDescription

Returns a character [Model](Model.md) equipped with everything specified in
the passed in [HumanoidDescription](HumanoidDescription.md).


Returns a character [Model](Model.md) equipped with everything specified in
the passed in [HumanoidDescription](HumanoidDescription.md), and is R6 or R15 as specified
by `rigType`. This method has been superseded by
[CreateHumanoidModelFromDescriptionAsync()](Players.md),
which should be used in new work.


**Parameters**

- description (`HumanoidDescription`): Specifies the appearance of the returned character.


- rigType (`HumanoidRigType`): Specifies whether the returned character will be R6 or R15.


- assetTypeVerification (`AssetTypeVerification`): The asset type verification mode.


**Returns**

- result (`Model`): A [Humanoid](Humanoid.md) character [Model](Model.md).


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Players:CreateHumanoidModelFromDescriptionAsync()|CreateHumanoidModelFromDescriptionAsync()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "Players"]

### Players:CreateHumanoidModelFromDescriptionAsync

Returns a character [Model](Model.md) equipped with everything specified in
the passed in [HumanoidDescription](HumanoidDescription.md). If
`HumanoidDescription.UseAvatarSettings` is set to true, Avatar Settings in
the experience will be applied to the returned model.


Returns a character [Model](Model.md) equipped with everything specified in
the passed in [HumanoidDescription](HumanoidDescription.md), and is R6 or R15 as specified
by `rigType`.


**Code Samples:** ["create-humanoid-model-from-description"]

**Parameters**

- description (`HumanoidDescription`): Specifies the appearance of the returned character.


- rigType (`HumanoidRigType`): Specifies whether the returned character will be R6 or R15.


- assetTypeVerification (`AssetTypeVerification`): The asset type verification mode.


**Returns**

- result (`Model`): A [Humanoid](Humanoid.md) character [Model](Model.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "Players"]

### Players:CreateHumanoidModelFromUserId

Returns a character Model set-up with everything equipped to match the
avatar of the user specified by the passed in userId.


Returns a character [Model](Model.md) set up with everything equipped to match
the avatar of the user specified by the passed in `userId`, including
whether that character is currently R6 or R15. This method has been
superseded by
[CreateHumanoidModelFromUserIdAsync()](Players.md),
which should be used in new work.


**Code Samples:** ["create-humanoid-model-from-userid"]

**Parameters**

- userId (`User`): The userId for a Roblox user. (The UserId is the number in the profile
of the user e.g www.roblox.com/users/1/profile).


**Returns**

- result (`Model`): A Humanoid character Model.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Players:CreateHumanoidModelFromUserIdAsync()|CreateHumanoidModelFromUserIdAsync()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:CreateHumanoidModelFromUserIdAsync

Returns a character Model set-up with everything equipped to match the
avatar of the user specified by the passed in userId.


Returns a character Model set-up with everything equipped to match the
avatar of the user specified by the passed in userId. This includes
whether that character is currently R6 or R15.


**Code Samples:** ["create-humanoid-model-from-userid"]

**Parameters**

- userId (`User`): The userId for a Roblox user. (The UserId is the number in the profile
of the user e.g www.roblox.com/users/1/profile).


**Returns**

- result (`Model`): A Humanoid character Model.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:GetBanHistoryAsync

Retrieves the ban and unban history of any user within the experience's
universe. This method is enabled and disabled by the
[Players.BanningEnabled](Players.md) property, which you can toggle in Studio.


Retrieves the ban and unban history of any user within the experience's
universe. This method returns a [BanHistoryPages](BanHistoryPages.md) instance that
inherits from [Pages](Pages.md). This method is enabled and disabled by the
[Players.BanningEnabled](Players.md) property, which you can toggle in Studio.

This function call will only succeed on production servers and not on
client devices or in Studio.

This API uses the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). You
will be able to utilize these APIs to manage your bans in third party
applications.


**Parameters**

- userId (`User`): The [Player.UserId](Player.md) of the player whose ban history to retrieve.


**Returns**

- result (`BanHistoryPages`): See [BanHistoryPages](BanHistoryPages.md) for return reference.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players", "Consequences"]

### Players:GetCharacterAppearanceAsync

Returns a [Model](Model.md) containing the assets which the player is wearing,
excluding gear.


This function returns a [Model](Model.md) containing the assets which the
player is wearing, excluding gear.

If you prefer a Luau table of information about these assets instead of a
model, use [Players:GetCharacterAppearanceInfoAsync()](Players.md).

This method behaves similar to [InsertService:LoadAsset()](InsertService.md), and is
like using [LoadAsset](InsertService.md) on the asset
information returned by [Players:GetCharacterAppearanceInfoAsync()](Players.md)
except faster.


**Code Samples:** ["how-to-get-a-character-s-appearance"]

**Parameters**

- userId (`User`): The [Player.UserId](Player.md) of the specified player.


**Returns**

- result (`Model`): A [Model](Model.md) containing the assets the player is wearing, excluding
gear.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:GetCharacterAppearanceInfoAsync

Returns information about the character appearance of a given user.


This function returns information about a player's avatar on the Roblox
website in the form of a dictionary. It is not to be confused with
[GetCharacterAppearanceAsync](Players.md),
which actually loads the assets described by this method. You can use
[InsertService:LoadAsset()](InsertService.md) to load the assets that are used in the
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
one [Humanoid](Humanoid.md) scaling property: `bodyType`, `head`, `height`,
`proportion`, `depth`, `width`.

#### Body Colors Sub-Table

The `bodyColors` table has the following keys, each a number corresponding
to a [BrickColor](../datatypes/BrickColor.md) ID number which can be used with
[BrickColor.new(id)](../datatypes/BrickColor.md): `leftArmColorId`, `torsoColorId`,
`rightArmColorId`, `headColorId`, `leftLegColorId`, `rightLegColorId`.


**Code Samples:** ["example-return-dictionary"]

**Parameters**

- userId (`User`): The \*_userId_ of the specified player.


**Returns**

- result (`Dictionary`): A dictionary containing information about the character appearance of
a given user.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:GetFriendsAsync

Returns a [FriendPages](FriendPages.md) object which contains information for all of
the given player's friends.


The GetFriendsAsync [Players](Players.md) function returns a [FriendPages](FriendPages.md)
object which contains information for all of the given user's friends. The
items within the [FriendPages](FriendPages.md) object are tables with the following
fields:

<table>
	<thead>
		<tr>
			<th>Name</th>
			<th>Type</th>
			<th>Description</th>
		</tr>
	</thead>
	<tr>
		<td>Id</td>
		<td>int64</td>
		<td>The friend's UserId</td>
	</tr>
	<tr>
		<td>Username</td>
		<td>string</td>
		<td>The friend's username</td>
	</tr>
    <tr>
      <td>DisplayName</td>
      <td>string</td>
      <td>The <code>Class.Player.DisplayName|display name</code> of the friend.</td>
    </tr>
</table>

See the code samples for an easy way to iterate over all a player's
friends.


**Code Samples:** ["print-roblox-friends"]

**Parameters**

- userId (`User`): The user ID of the player being specified.


**Returns**

- result (`FriendPages`): A [FriendPages](FriendPages.md) object containing information for all of the
given user's friends.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players", "Social"]

### Players:GetHumanoidDescriptionFromOutfitId

Returns the HumanoidDescription for a specified outfit, which will be set
with the parts/colors/Animations etc of the outfit.


Returns the [HumanoidDescription](HumanoidDescription.md) for the specified `outfitId`, set
with the parts, colors, animations, and other properties of the outfit. An
outfit can be one created by a user, or the outfit for a bundle created by
Roblox. This method has been superseded by
[GetHumanoidDescriptionFromOutfitIdAsync()](Players.md),
which should be used in new work.


**Code Samples:** ["get-humanoiddescription-from-outfitid"]

**Parameters**

- outfitId (`int64`): The ID of the outfit for which the HumanoidDescription is sought.


**Returns**

- result (`HumanoidDescription`): HumanoidDescription initialized with the specification for the passed
in outfitId.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Players:GetHumanoidDescriptionFromOutfitIdAsync()|GetHumanoidDescriptionFromOutfitIdAsync()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "Players"]

### Players:GetHumanoidDescriptionFromOutfitIdAsync

Returns the HumanoidDescription for a specified outfit, which will be set
with the parts/colors/Animations etc of the outfit.


Returns the HumanoidDescription for a specified outfitId, which will be
set with the parts/colors/Animations etc of the outfit. An outfit can be
one created by a user, or it can be the outfit for a bundle created by
Roblox.


**Code Samples:** ["get-humanoiddescription-from-outfitid"]

**Parameters**

- outfitId (`int64`): The ID of the outfit for which the HumanoidDescription is sought.


**Returns**

- result (`HumanoidDescription`): HumanoidDescription initialized with the specification for the passed
in outfitId.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "Players"]

### Players:GetHumanoidDescriptionFromUserId

Returns a HumanoidDescription which specifies everything equipped for the
avatar of the user specified by the passed in userId.


Returns a [HumanoidDescription](HumanoidDescription.md) which specifies everything equipped
for the avatar of the user specified by the passed in `userId`, including
scales and body colors. This method has been superseded by
[GetHumanoidDescriptionFromUserIdAsync()](Players.md),
which should be used in new work.


**Code Samples:** ["get-humanoiddescription-from-userid"]

**Parameters**

- userId (`User`): The userId for a Roblox user. (The UserId is the number in the profile
of the user e.g www.roblox.com/users/1/profile).


**Returns**

- result (`HumanoidDescription`): HumanoidDescription initialized with the passed in user's avatar
specification.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This method has been superseded by
`Class.Players.GetHumanoidDescriptionFromUserIdAsync|GetHumanoidDescriptionFromUserIdAsync()`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "Players"]

### Players:GetHumanoidDescriptionFromUserIdAsync

Returns a HumanoidDescription which specifies everything equipped for the
avatar of the user specified by the passed in userId.


Returns a HumanoidDescription which specifies everything equipped for the
avatar of the user specified by the passed in userId. Also includes scales
and body colors.


**Code Samples:** ["get-humanoiddescription-from-userid"]

**Parameters**

- userId (`User`): The userId for a Roblox user. (The UserId is the number in the profile
of the user e.g www.roblox.com/users/1/profile).


**Returns**

- result (`HumanoidDescription`): HumanoidDescription initialized with the passed in user's avatar
specification.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "Players"]

### Players:GetNameFromUserIdAsync

Sends a query to the Roblox website for the username of an account with a
given [UserId](Player.md).


The GetNameFromUserIdAsync [Players](Players.md) function will send a query to
the Roblox website asking what the username is of the account with the
given [UserId](Player.md).

This method errors if no account exists with the given UserId. If you
aren't certain such an account exists, it's recommended to wrap calls to
this function with `LuaGlobals.pcall()`. In addition, you can
manually cache results to make future calls with the same UserId fast. See
the code samples to learn more.


**Code Samples:** ["Name-From-UserId", "Name-From-UserId-Cache"]

**Parameters**

- userId (`User`): The [Player.UserId](Player.md) of the player being specified.


**Returns**

- result (`string`): The name of a user with the specified [Player.UserId](Player.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:GetPlayerByUserId

Returns the [Player](Player.md) with the given [UserId](Player.md) if
they are in-experience.


This function searches each [Player](Player.md) in [Players](Players.md) for one
whose [Player.UserId](Player.md) matches the given `userId`. If such a player
does not exist, it returns `nil`.

This method is useful in finding the purchaser of a developer product
using [MarketplaceService.ProcessReceipt](MarketplaceService.md) which provides a table
that includes the purchaser's [UserId](Player.md) and not a
reference to the [Player](Player.md) object itself. Most experiences will
require a reference to the player in order to grant products.


**Code Samples:** ["Players-GetPlayerByUserId1"]

**Parameters**

- userId (`User`): The [Player.UserId](Player.md) of the player being specified.


**Returns**

- result (`Player`): The [Player](Player.md) with the given [Player.UserId](Player.md), or `nil` if
no connected player has that UserId.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Players"]

### Players:GetPlayerFromCharacter

Returns the [Player](Player.md) whose [Player.Character](Player.md) matches the
given instance, or `nil` if one cannot be found.


This function returns the [Player](Player.md) associated with the given
[Player.Character](Player.md), or `nil` if one cannot be found. It is
equivalent to the following function:

```lua
local function getPlayerFromCharacter(character)
	for _, player in game:GetService("Players"):GetPlayers() do
		if player.Character == character then
			return player
		end
	end
end
```

This method is often used when some event in player's character fires
(such as their [Humanoid](Humanoid.md) [dying](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md%29). Such an
event might not directly reference the Player object, but this method
provides easy access. The inverse of this function can be described as
getting the Character of a Player. To do this, simply access the Character
property.


**Code Samples:** ["Players-GetPlayerFromCharacter1"]

**Parameters**

- character (`Model`): A character instance that you want to get the player from.


**Returns**

- result (`Player`): The [Player](Player.md) whose [Player.Character](Player.md) matches the given
model, or `nil` if one cannot be found.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

**Simulationaccess:** true

### Players:GetPlayers

Returns a table of all presently connected [Player](Player.md) objects.


This method returns a table of all presently connected [Player](Player.md)
objects. It functions the same way [Instance:GetChildren()](Instance.md) would
except that it only returns [Player](Player.md) objects found under
[Players](Players.md). When used with a `for` loop, it is useful for iterating
over all players in an experience.

```lua
local Players = game:GetService("Players")

for _, player in Players:GetPlayers() do
	print(player.Name)
end
```

Scripts that connect to [Players.PlayerAdded](Players.md) are often trying to
process every Player that connects to the experience. This method is
useful for iterating over already-connected players that wouldn't fire
[PlayerAdded](Players.md). Using this method ensures that no
player is missed!

```lua
local Players = game:GetService("Players")

local function onPlayerAdded(player)
	print("Player: " .. player.Name)
end

for _, player in Players:GetPlayers() do
	onPlayerAdded(player)
end
Players.PlayerAdded:Connect(onPlayerAdded)
```


**Code Samples:** ["Give-Sparkles-to-Everyone"]

**Returns**

- result (`List<Player>`): A table containing all the players in the server.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Players"]

### Players:getPlayers

**Returns**

- result (`List<Player>`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function is a deprecated variant of `Class.Players:GetPlayers()`
which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:GetProfileConfigurationFromUserIdAsync

Returns the profile configuration of a user as a dictionary.


Returns the profile configuration of the user specified by the given
[Player.UserId](Player.md) as a dictionary. The dictionary can include a
`BackgroundAssetId` field for the user's profile background asset ID and a
`FrameAssetId` field for the user's profile frame image asset ID.

Can only be called from the server and is throttled to a limited number of
requests per minute.


**Parameters**

- userId (`User`): The [Player.UserId](Player.md) of the user whose profile configuration to
retrieve.


**Returns**

- result (`ProfileConfiguration`): A dictionary containing the user's profile configuration, such as the
background asset ID.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "Players"]

### Players:GetUserIdFromNameAsync

Sends a query to the Roblox website for the [userId](Player.md)
of an account with a given username.


This function will send a query to the Roblox website asking what the
[Player.UserId](Player.md) is of the account with the given [Player](Player.md)
name.

This method errors if no account exists with the given username. If you
aren't certain such an account exists, it's recommended to wrap calls to
this function with `LuaGlobals.pcall()`. In addition, you can
manually cache results to quickly make future calls with the same
username. See the code samples to learn more.


**Code Samples:** ["UserId-From-Name", "UserId-From-Name-Cache"]

**Parameters**

- userName (`string`): The username of the player being specified.


**Returns**

- result (`int64`): The [Player.UserId](Player.md) of a user whose name is specified.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:GetUserThumbnailAsync

Returns the content URL of a player thumbnail given the size and type, as
well as a boolean describing if the image is ready to use.


This function returns the content URL of an image of a player's avatar
given their [UserId](Player.md), the desired image size as a
[ThumbnailSize](../enums/ThumbnailSize.md) enum, and the desired type as a [ThumbnailType](../enums/ThumbnailType.md)
enum. It also returns a boolean describing if the image is ready to use.

Most often, this method is used with [ImageLabel.Image](ImageLabel.md) or
[Decal.Texture](Decal.md) to display user avatar pictures in an experience.


**Code Samples:** ["display-player-thumbnail"]

**Parameters**

- userId (`User`): The [Player.UserId](Player.md) of the player being specified.


- thumbnailType (`ThumbnailType`): A [ThumbnailType](../enums/ThumbnailType.md) describing the type of thumbnail.


- thumbnailSize (`ThumbnailSize`): A [ThumbnailSize](../enums/ThumbnailSize.md) specifying the size of the thumbnail.


**Returns**

- result (`Tuple`): A tuple containing the content URL of a user thumbnail based on the
specified parameters, and a bool describing if the image is ready to
be used or not.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:playerFromCharacter

**Parameters**

- character (`Model`): 

**Returns**

- result (`Player`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function is a deprecated variant of
`Class.Players:GetPlayerFromCharacter()` which should be used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:players

Returns a list of players in an experience.


This function was once used to return a list of players in an experience,
but has since been deprecated in favor of [Players:GetPlayers()](Players.md)


**Returns**

- result (`List<Player>`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.Players:GetPlayers()` which should
be used in all new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:SetChatStyle

Sets whether BubbleChat and ClassicChat are being used, and tells TeamChat
and [Chat](Chat.md) what to do.


This function sets whether BubbleChat and ClassicChat are being used, and
tells TeamChat and Chat what to do using the [ChatStyle](../enums/ChatStyle.md) enum. Since
this item is protected, attempting to use it in a [Script](Script.md) or
[LocalScript](LocalScript.md) will cause an error.

This function is used internally when the chat mode is set by the
experience.


**Code Samples:** ["setting-a-player-s-chat-style"]

**Parameters**

- style (`ChatStyle`): The specified chat style being set.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:TeamChat

Makes the local player chat the given message, which will only be viewable
by users on the same team.


This function makes the [Players.LocalPlayer](Players.md) chat the given
message, which will only be viewable by users on the same team. Since this
item is protected, attempting to use it in a [Script](Script.md) or
[LocalScript](LocalScript.md) will cause an error.

This function is used internally when the [Players.LocalPlayer](Players.md)
sends a message to their team.


**Code Samples:** ["sending-team-chat"]

**Parameters**

- message (`string`): The message being chatted.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### Players:UnbanAsync

Unbans players banned from [Players:BanAsync()](Players.md) or the User
Restrictions Open Cloud API. This method is enabled and disabled by the
[Players.BanningEnabled](Players.md) property, which you can toggle in Studio.


Unbans players banned from [Players:BanAsync()](Players.md) or the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). This
method is enabled and disabled by the [Players.BanningEnabled](Players.md)
property, which you can toggle in Studio.

Like [Players:BanAsync()](Players.md), this method takes in a `config`
dictionary that will let you bulk unban users. This configures the users
that are unbanned and the scope from which they are unbanned from.

Unbans will only take effect on bans with the same `ApplyToUniverse`
scope. For example, an unban with `ApplyToUniverse` set to `true` will not
invalidate a previous ban with `ApplyToUniverse` set to `false`. In other
words, a universe level unban will not invalidate a place level ban. The
opposite also holds true.

For the case where a user's device may be blocked by a ban where
`ApplyDeviceBlock` was set to `true`, an unban applied by this method will
override the device block for the unbanned player. Please note that
unbanning a user through any other method, such as the Open Cloud API or
the Creator Hub, will not lift the device block.

This method invokes a HTTP call to backend services, which are throttled
and may fail. If you are calling this API with multiple UserIds, this
method will attempt to make this HTTP call for each UserId. It will then
aggregate any error messages and join them as a comma separated list. For
example, if this method is invoked for five `UserIds`: `{1, 2, 3, 4, 5}`
and requests for users 2 and 4 fail then the following error message
appears:
`HTTP failure for UserId 2: Timedout, HTTP 504 (Service unavailable) failure for UserId 4: Service exception.`
The message will always include `failure for UserId {}` if it is an HTTP
error. It is undefined behavior if you pass in both valid and invalid
UserIds, i.e. a `UserId` that is not a positive number, as some network
requests may succeed before all input is validated.

Because of the risks associated with banning users, this method may only
be called on the backend server. Client side calls will result in an
error. You may test this API in Studio, Team Create, and Team Test, but
the bans will not apply to production. This function call will only
attempt ban requests on production servers and not in Studio testing.
However, all input validation steps will still work in Studio.

This API uses the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). You
will be able to utilize these APIs to manage your bans in third party
applications.


**Code Samples:** ["Players-Unban"]

**Parameters**

- config (`Dictionary`): <table><thead>
<tr>
  <th>Name</th>
  <th>Type</th>
  <th>Description</th>
</tr></thead>
<tbody>
  <tr>
    <td><code>UserIds</code></td>
    <td>array</td>
    <td>UserIDs to be force allowed into the experience(s). 
 
Max size is <code>50</code>.</td>
  </tr>
  <tr>
    <td><code>ApplyToUniverse</code></td>
    <td>boolean</td>
    <td>Propagates the unban to all places within this universe.
</td>
  </tr>
</tbody>
</table>


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players", "Consequences"]

## Events

### Players.PlayerAdded

Fires when a player enters the experience.


This event fires when a player enters the experience, such as loading the
player's saved [GlobalDataStore](GlobalDataStore.md) data.

This can be used alongside the [Players.PlayerRemoving](Players.md) event, which
fires when a player is about to leave the experience. For instance, if you
would like print a message every time a new player joins or leaves:

```lua
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	print(player.Name .. " joined the experience!")
end)

Players.PlayerRemoving:Connect(function(player, reason)
	print(player.Name .. " left the experience! Reason: " .. tostring(exitReason))
end)
```

If you want to track when a player's character is added or removed from
the experience, such as when a player respawns or dies, you can use the
[Player.CharacterAdded](Player.md) and [Player.CharacterRemoving](Player.md)
functions.

Note that this event does not work as expected in a solo playtest mode
because the player is created before scripts run that connect to
[PlayerAdded](Players.md). To handle this case, as well as
cases in which the script is added into the experience after a player
enters, create an `onPlayerAdded()` function that you can call to handle a
player's entrance.


**Code Samples:** ["Players-PlayerAdded1"]

**Parameters**

- player (`Player`): An instance of the player that joined the experience.


**Security:** None

**Capabilities:** ["Players"]

### Players.PlayerMembershipChanged

Fires when the experience server recognizes that a player's membership has
changed.


This event fires when the experience server recognizes that a player's
membership has changed. Note, however, that the server will only attempt
to check and update the membership **after** the Premium modal has been
closed. Thus, to account for cases where the user purchases Premium
**outside** of the experience while playing, you must still prompt them to
purchase Premium; this will then show a message telling them they're
already upgraded and, once they close the modal, the server will update
their membership and trigger this event.

To learn more about and incorporating Premium into your experience and
monetizing with the engagement-based payouts system, see
[Engagement-Based Payouts](../../../production/monetization/engagement-based-payouts.md).

See also:

- [MarketplaceService:PromptPremiumPurchase()](MarketplaceService.md), used to prompt a
  user to purchase Premium
- [MarketplaceService.PromptPremiumPurchaseFinished](MarketplaceService.md), fires when the
  Premium purchase UI closes


**Code Samples:** ["handling-premium-membership-changes"]

**Parameters**

- player (`Player`): The [Player](Player.md) whose membership has changed.


**Security:** None

**Capabilities:** ["Players"]

### Players.PlayerRemoving

Fires when a player is about to leave the experience.


This event fires right before a [Player](Player.md) leaves the experience,
before [ChildRemoved](Instance.md) fires on
[Players](Players.md), and behaves somewhat similarly to
[Instance.DescendantRemoving](Instance.md). Since it fires before the actual
removal of a [Player](Player.md), this event is useful for storing player data
using a [GlobalDataStore](GlobalDataStore.md).

This can be used alongside the [Player.PlayerAdded](Player.md) event, which
fires when a player joins the experience. For instance, to print a message
every time a new player joins or leaves:

```lua
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	print(player.Name .. " joined the experience!")
end)

Players.PlayerRemoving:Connect(function(player, exitReason)
	print(player.Name .. " left the experience! - Reason: " .. tostring(exitReason))
end)
```

If you want to track when a player's character is added or removed from
the experience, such as when a player respawns or dies, you can use the
[Player.CharacterAdded](Player.md) and [Player.CharacterRemoving](Player.md)
functions.


**Code Samples:** ["Players-PlayerRemoving1"]

**Parameters**

- player (`Player`): An instance of the player that is leaving.


- reason (`PlayerExitReason`): Enum.PlayerExitReason in attempt to inform why.


**Security:** None

**Capabilities:** ["Players"]

### Players.UserSubscriptionStatusChanged

Fires when the experience server recognizes that the user's status for a
certain subscription has changed.


This event fires when the experience server recognizes that the user's
status for a certain subscription has changed. Note that the server only
attempts to check and update the status **after** the Subscription
Purchase modal has been closed. To account for cases in which the user
purchases the subscription **outside** of the experience while playing,
you must still prompt them to purchase the subscription; the prompt shows
a message telling the user they're already subscribed, and after they
close the modal, the server updates their subscription status and triggers
this event.

Note that only server scripts receive this event.


**Parameters**

- user (`Player`): User whose subscription status has changed.


- subscriptionId (`string`): The ID of the subscription with a status change.


**Security:** None

**Capabilities:** ["Players", "Monetization"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#players) — 40 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
