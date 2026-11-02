---
title: VoiceChatService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/VoiceChatService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VoiceChatService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VoiceChatService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VoiceChatService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**VoiceChatService** is responsible for voice chat's high-level functionality.


**VoiceChatService** is responsible for voice chat's high-level functionality.
This mostly consists of configuration options, and functions that are not
specifically-controlled by more-specific instances.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Properties

### VoiceChatService.DefaultDistanceAttenuation

Determines which distance attenuation curve the default voice chat setup
uses when [AudioDeviceInput](AudioDeviceInput.md) and [AudioEmitter](AudioEmitter.md) objects are
generated.


This property controls the default distance attenuation curve assigned to
any generated [AudioEmitter](AudioEmitter.md) instances in the default voice chat
setup.

This property only has an effect if
[EnableDefaultVoice](VoiceChatService.md) and
[UseAudioApi](VoiceChatService.md) are both enabled, since
no [AudioEmitters](AudioEmitter.md) are otherwise generated.


**Type:** VoiceChatDistanceAttenuationType

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Chat"]

### VoiceChatService.EnableDefaultVoice

Controls whether each voice-eligible player can be heard as though they
were speaking through their character.


When enabled, each voice-eligible player can be heard as though they were
speaking through their character. The implementation details of the voice
setup depend on [UseAudioApi](VoiceChatService.md).

When [UseAudioApi](VoiceChatService.md) is
[Enabled](../enums/AudioApiRollout.md), disabling this property disables the
default setup, but [AudioDeviceInput](AudioDeviceInput.md) will still work. Conversely,
when [UseAudioApi](VoiceChatService.md) is
[Disabled](../enums/AudioApiRollout.md), disabling the default voice setup
effectively disables voice chat altogether.


**Type:** boolean

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Chat"]

### VoiceChatService.EnableVoiceVolumeControls

Controls whether Roblox's built-in voice chat volume controls are
available to players.


This [RolloutState](../enums/RolloutState.md) property controls whether Roblox's built-in voice
chat volume controls are available to players, including a global voice
chat volume slider and per-user volume adjustments.

When set to [Enabled](../enums/RolloutState.md), these controls are available to
players. When set to [Disabled](../enums/RolloutState.md), the built-in controls
are hidden, though creators can still implement their own custom voice
volume controls. [Default](../enums/RolloutState.md) follows the default for this
feature.

If [UseAudioApi](VoiceChatService.md) is disabled, this
property has no effect and built-in controls will be hidden.


**Type:** RolloutState

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Chat"]

### VoiceChatService.UseAudioApi

Controls whether voice chat is represented and controlled by
[AudioDeviceInput](AudioDeviceInput.md) objects.


If [Enabled](../enums/AudioApiRollout.md), the voice chat setup is represented and
controlled by [AudioDeviceInput](AudioDeviceInput.md) objects. More specifically:

- An [AudioDeviceInput](AudioDeviceInput.md) will be created and parented to each
  voice-eligible [Player](Player.md).
- An [AudioEmitter](AudioEmitter.md) will be created and parented to each
  voice-eligible player's [Player.Character](Player.md).
- An [AudioListener](AudioListener.md) will be created and parented to
  [Workspace.CurrentCamera](Workspace.md).

You can disable the default setup by setting
[VoiceChatService.EnableDefaultVoice](VoiceChatService.md) to `false`.

If [Disabled](../enums/AudioApiRollout.md), the voice chat setup is done through
an internal-only system.

Currently, setting this to [Automatic](../enums/AudioApiRollout.md) has the same
meaning as [Disabled](../enums/AudioApiRollout.md). However, in the future,
[Automatic](../enums/AudioApiRollout.md) will become
[Enabled](../enums/AudioApiRollout.md), so that new experiences can achieve
greater customization over voice.


**Type:** AudioApiRollout

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio", "Chat"]

## Methods

### VoiceChatService:GetChatGroupsAsync

Returns chat group IDs that indicate which players can voice chat
together.


Returns a sorted array of arrays of chat group IDs for the given players.
Each chat group ID is a string that represents a communication-compatible
group within the current universe.

If two or more players share the same chat group ID, those players are
eligible to voice chat with each other based on their age-check status,
voice chat eligibility, and communication settings.

This method is server-side only and intended for real-time use cases such
as matchmaking and teleporting. Chat group IDs are unique to the current
universe, may change over time, and should not be stored once the user has
left the experience. While you can hold onto the data returned for the
purposes of gameplay while the user is in the experience, this data should
not be stored after they've left.

To use this method, you must enable **Chat & Voice Groups APIs** in
**Experience Settings** ⟩ **Communication** in Roblox Studio and agree to
the Roblox Terms of Use.

In Roblox Studio this API is only available when the experience is running
in **Team Test**.


**Code Samples:** ["VoiceChatService-Chat-Groups-Teleport", "VoiceChatService-GetChatGroupsAsync"]

**Parameters**

- players (`Instances`): A list of [Players](Player.md) currently in the experience to
evaluate for voice chat compatibility.


**Returns**

- result (`Array`): A sorted array of arrays of chat group ID strings. Players who share a
matching chat group ID are eligible to voice chat with each other.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "Chat"]

### VoiceChatService:IsVoiceEnabledForUserIdAsync

Returns whether or not the given user has voice enabled.


Returns whether or not the given user has voice enabled. On the
client-side, this can only be used to check the voice status of the local
player. On the server-side, this can only check the voice status for
players in that server.

This function can throw an error if the HTTP call fails.


**Code Samples:** ["VoiceChatService-IsVoiceEnabledForUserIdAsync"]

**Parameters**

- userId (`User`): The [Player.UserId](Player.md) to check.


**Returns**

- result (`boolean`): If that user has voice enabled.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio", "Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#voicechatservice) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
