---
title: UserGameSettings — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UserGameSettings.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserGameSettings.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UserGameSettings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserGameSettings.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

`UserGameSettings` is a singleton class found inside of the
[UserSettings](UserSettings.md) singleton. It holds various persistent settings relating
to how the user wants to control their camera, and their character.


`UserGameSettings` is a singleton class found inside of the
[UserSettings](UserSettings.md) singleton. It holds various persistent settings relating
to how the user wants to control their camera, and their character.

The properties on this class reflect both the user-facing options exposed in
the in-game settings menu (such as graphics quality, master volume, camera and
control modes) as well as other contextual user-configurable state that is not
surfaced in the menu itself (such as internal onboarding progress, VR comfort
options, window layout, and debug or profiling configuration). As a result,
some properties listed here may not correspond to anything visible in the
settings UI, and many are restricted to internal Roblox scripts.

You can access this object from a [LocalScript](LocalScript.md) via:

```lua
UserSettings():GetService("UserGameSettings")
```

This object is intended to be used on the client only, as it serves no purpose
on the server. It will also reflect your own settings when testing in Roblox
Studio.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["UserGameSettings-Listener"]

## Properties

### UserGameSettings.AllTutorialsDisabled

Indicates whether all in-game tutorials have been disabled by the user.


Indicates whether all in-game tutorials have been disabled by the user.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.BadgeVisible

Indicates whether badge notifications are visible to the client.


Indicates whether badge notifications are visible to the client.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.CameraMode

The custom camera mode currently in-use by the client.


The custom camera mode currently in-use by the client.


**Type:** CustomCameraMode

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.ChatVisible

Indicates whether the in-game chat is visible to the client.


Indicates whether the in-game chat is visible to the client.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.ComputerCameraMovementMode

The camera movement mode currently in-use by the client on desktop.


The camera movement mode currently in-use by the client on desktop.


**Type:** ComputerCameraMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### UserGameSettings.ComputerMovementMode

The type of controls being used by the client on desktop.


The type of controls being used by the client on desktop.


**Type:** ComputerMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### UserGameSettings.ControlMode

Toggles whether or not the client can use the Mouse Lock Switch mode.


Toggles whether or not the client can use the Mouse Lock Switch mode.


**Type:** ControlMode

**Deprecation Message:** This property has been deprecated. You can enable mouse-locked
third-person control, or "Shift Lock Mode", through the
`Enum.MouseBehavior` in
`Class.PlayerScripts:RegisterTouchCameraMovementMode()` and
`Class.PlayerScripts:RegisterComputerCameraMovementMode()`.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### UserGameSettings.Fullscreen

Indicates whether the client's window is currently in full screen mode.


Indicates whether the client's window is currently in full screen mode.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.GamepadCameraSensitivity

Describes how sensitive the camera is when using a gamepad.


Describes how sensitive the camera is when using a gamepad.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### UserGameSettings.GraphicsOptimizationMode

The graphics optimization mode used by the client to balance visual
quality and performance.


The graphics optimization mode used by the client to balance visual
quality and performance.


**Type:** GraphicsOptimizationMode

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.GraphicsQualityLevel

The current graphics quality level being used by the client.


The current graphics quality level being used by the client.


**Type:** int

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.HasEverUsedVR

Indicates whether the user has ever launched the client in VR mode.


Indicates whether the user has ever launched the client in VR mode.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.MasterVolume

A float between 0 and 1 representing the volume of the game's client.


A <a href="../../../luau/numbers.md">float</a> between 0 and 1
representing the volume of the game's client.


**Type:** float

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.MasterVolumeStudio

A float between 0 and 1 representing the master volume used in Roblox
Studio.


A float between 0 and 1 representing the master volume used in Roblox
Studio.


**Type:** float

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.MaxQualityEnabled

Indicates whether the client's graphics quality is set to the maximum
available level.


Indicates whether the client's graphics quality is set to the maximum
available level.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.MouseSensitivity

A float between 0 and 4 representing the sensitivity of the client's
camera sensitivity.


A float between 0 and 4 representing the sensitivity of the client's
camera sensitivity.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### UserGameSettings.OnboardingsCompleted

A comma-separated list of onboarding IDs that the user has completed.


A comma-separated list of onboarding IDs that the user has completed.


**Type:** string

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### UserGameSettings.PartyVoiceVolume

A float between 0 and 1 representing the volume of party voice chat.


A float between 0 and 1 representing the volume of party voice chat.


**Type:** float

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.PeoplePageLayout

The layout style used to display the people page in the in-game menu.


The layout style used to display the people page in the in-game menu.


**Type:** PeoplePageLayout

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.PlayerListVisible

Indicates whether the in-game player list is visible to the client.


Indicates whether the in-game player list is visible to the client.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.PlayerNamesEnabled

Indicates whether player names are displayed above characters in the game.


Indicates whether player names are displayed above characters in the game.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.RCCProfilerRecordFrameRate

Internal MicroProfiler setting specifying the frame rate used when
capturing server-side RCC profiler data.


Internal MicroProfiler setting specifying the frame rate used when
capturing server-side RCC profiler data.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.RCCProfilerRecordTimeFrame

Internal MicroProfiler setting specifying the duration over which
server-side RCC profiler data is captured.


Internal MicroProfiler setting specifying the duration over which
server-side RCC profiler data is captured.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.RotationType

Controls how the client's character is rotated.


Controls how the client's character is rotated.


**Type:** RotationType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### UserGameSettings.SavedQualityLevel

The graphics quality level set by the client.


The graphics quality level set by the client.


**Type:** SavedQualitySetting

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Players"]

### UserGameSettings.StartMaximized

Indicates whether Roblox Studio should launch in a maximized window.


Indicates whether Roblox Studio should launch in a maximized window.


**Type:** boolean

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.StartScreenPosition

The screen position of the client's window when the application launches.


The screen position of the client's window when the application launches.


**Type:** Vector2

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.StartScreenSize

The size of the client's window when the application launches.


The size of the client's window when the application launches.


**Type:** Vector2

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.TouchCameraMovementMode

The camera type in-use by the client while on a mobile device.


The camera type in-use by the client while on a mobile device.


**Type:** TouchCameraMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### UserGameSettings.TouchMovementMode

The type of controls being used by the client on a mobile device.


The type of controls being used by the client on a mobile device.


**Type:** TouchMovementMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### UserGameSettings.UsedCoreGuiIsVisibleToggle

Indicates whether the user has toggled the visibility of core GUI
elements.


Indicates whether the user has toggled the visibility of core GUI
elements.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.UsedCustomGuiIsVisibleToggle

Indicates whether the user has toggled the visibility of custom GUI
elements.


Indicates whether the user has toggled the visibility of custom GUI
elements.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.UsedHideHudShortcut

Indicates whether the user has used the keyboard shortcut for hiding the
HUD.


Indicates whether the user has used the keyboard shortcut for hiding the
HUD.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.VignetteEnabled

Indicates whether the VR vignette comfort effect is enabled.


Indicates whether the VR vignette comfort effect is enabled.


**Type:** boolean

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.VoiceChatVolume

A float between `0` and `2` representing the volume of in-game voice chat.


A float between `0` and `2` representing the volume of in-game voice chat.


**Type:** float

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.VREnabled

Indicates whether the client is currently running in VR mode.


Indicates whether the client is currently running in VR mode.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.VRRotationIntensity

The intensity of camera rotation when turning in VR.


The intensity of camera rotation when turning in VR.


**Type:** int

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### UserGameSettings.VRSmoothRotationEnabled

Indicates whether smooth rotation is used instead of snap rotation in VR.


Indicates whether smooth rotation is used instead of snap rotation in VR.


**Type:** boolean

**Security:** {"read": "None", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### UserGameSettings:GetCameraYInvertValue

Returns the camera's Y-invert value.


Returns the camera's Y-invert value.


**Returns**

- result (`int`): The camera's current Y-axis inversion multiplier.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### UserGameSettings:GetOnboardingCompleted

Checks if onboarding has been completed.


Checks whether or not the given onboarding has been completed yet, which
is useful for avoiding showing the onboarding animation again.

If onboardingId is not one of the accepted IDs, an error is thrown.

The onboarding process is one-way. This means that, as a developer, you
can force the onboarding process to completion but cannot reset it.

See also:

- [UserGameSettings:SetOnboardingCompleted()](UserGameSettings.md), sets onboarding as
  completed


**Parameters**

- onboardingId (`string`): The onboarding ID to inquire about.


**Returns**

- result (`boolean`): Whether or not the onboarding in particular has been completed yet.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### UserGameSettings:InFullScreen

Returns true if the user's Roblox window is in full screen mode.


Returns true if the user's Roblox window is in full screen mode.


**Returns**

- result (`boolean`): Whether the user's Roblox window is in full screen mode.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### UserGameSettings:InStudioMode

Returns true if the client's game session is in Roblox Studio.


Returns true if the client's game session is in Roblox Studio.


**Returns**

- result (`boolean`): Whether the current client session is running in Roblox Studio.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### UserGameSettings:SetCameraYInvertVisible

If called, Roblox toggles the menu option to invert the user's camera y
axis.


If called, Roblox toggles the menu option to invert the user's camera y
axis.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### UserGameSettings:SetGamepadCameraSensitivityVisible

If called, Roblox toggles the menu option to control the camera
sensitivity with gamepads.


If called, Roblox toggles the menu option to control the camera
sensitivity with gamepads.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### UserGameSettings:SetOnboardingCompleted

Sets onboarding as completed.


Sets the given onboarding as completed, so it won't be shown again to the
user the next time they play.

Currently, this function only accepts
[DynamicThumbstick](../../../luau/strings.md), and it is used to
persistently track whether or not the player has finished the tutorial for
the Dynamic Thumbstick control scheme. If onboardingId is not one of the
accepted IDs, an error is thrown.

The onboarding process is one-way. This means that, as a developer, you
can force the onboarding process to completion but cannot reset it.

See also:

- [UserGameSettings:GetOnboardingCompleted()](UserGameSettings.md), checks if onboarding
  has been completed


**Parameters**

- onboardingId (`string`): The onboarding ID to set as completed.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

## Events

### UserGameSettings.FullscreenChanged

Fires if the user's full screen mode is changed.


Fires if the user's full screen mode is changed. The event will only fire
on desktop devices that can toggle full screen mode. The game will always
be in full screen on mobile devices and consoles.


**Code Samples:** ["Full-Screen-Mode-Detection"]

**Parameters**

- isFullscreen (`boolean`): Whether the user's Roblox window is now in full screen mode.


**Security:** None

### UserGameSettings.StudioModeChanged

Fired when the user's client switches between Studio mode and in-game
mode. This gets fired periodically in Roblox Studio when a session starts.


Fired when the user's client switches between Studio mode and in-game
mode. This gets fired periodically in Roblox Studio when a session starts.


**Parameters**

- isStudioMode (`boolean`): Whether the client session is now running in Roblox Studio.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#usergamesettings) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
