---
title: ExperienceInviteOptions — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ExperienceInviteOptions.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceInviteOptions.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ExperienceInviteOptions

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ExperienceInviteOptions.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to customize a player invite prompt.


Used to customize a
[player invite prompt](../../../production/promotion/invite-prompts.md), such
as to customize the prompt message, target a specific friend, or include
launch data in the invite.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Properties

### ExperienceInviteOptions.InviteMessageId

Asset ID that maps to a **Notification** asset type.


Asset ID that maps to a **Notification** asset type. This asset is used to
store/localize a custom string for the invite notification that friends
receive. See
[Setting Notification Options](../../../production/promotion/invite-prompts.md#setting-notification-options)
for details.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Social"]

### ExperienceInviteOptions.InviteUser

Roblox [UserId](Player.md) of the specific friend to invite.


Roblox [UserId](Player.md) of the specific friend to invite; if
not provided, the player will be prompted to pick from a list of friends.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Social"]

### ExperienceInviteOptions.LaunchData

Used to set a parameter in [Player:GetJoinData()](Player.md) when a friend
joins from the invite notification.


Used to set a parameter in [Player:GetJoinData()](Player.md) when a friend
joins from the invite notification; maximum of 200 characters. See
[Include launch data](../../../production/promotion/invite-prompts.md#include-launch-data)
for a usage example.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Social"]

### ExperienceInviteOptions.PromptMessage

Custom text shown on the invite prompt for the sending player.


Custom text shown on the invite prompt for the sending player, for example
"Ask your friends to join the adventure!" for a multi-friend invite
prompt, or "Invite this friend to join the adventure!" for a specific
friend invite prompt.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Social"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#experienceinviteoptions) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
