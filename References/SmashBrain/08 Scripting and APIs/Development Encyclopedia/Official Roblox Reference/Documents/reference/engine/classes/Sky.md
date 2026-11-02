---
title: Sky — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Sky.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sky.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Sky

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sky.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Changes the default appearance of the experience's sky.


The `Sky` object, when placed inside [Lighting](Lighting.md), changes the default
appearance of the experience's sky. This object's
[skybox](../../../environment/skybox.md) is composed of six sides, like a
cube. Rotation of the skybox can be changed through
[SkyboxOrientation](Sky.md).

The skybox sun, moon, and other celestial objects remain visible unless you
turn off the [CelestialBodiesShown](Sky.md) property.
By adjusting the [StarCount](Sky.md) property, you can change how
many stars appear in the sky at night.

This object can also be used as a cubemap for reflections in
[ViewportFrames](ViewportFrame.md), in which case only the [Sky](Sky.md)
object's six‑side `Skybox[…]` properties are used. For details, see
[viewport frames](../../../ui/viewport-frames.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### Sky.CelestialBodiesShown

Sets whether the sun, moon, and stars will render in the skybox.


Determines whether the sun, moon, and stars are rendered in the skybox.
Defaults to `true`. When set to `false`, the sun, moon, and stars are
hidden, regardless of the values of other properties.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.MoonAngularSize

The perceived angular size of the moon while using this skybox, in
degrees. Defaults to `11` and is clamped to the range `[0, 60]`.


The perceived angular size of the moon while using this skybox, measured
in degrees.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.MoonTextureContent

The image displayed for the moon while using this skybox.


The [Content](../datatypes/Content.md) image displayed for the moon while using this
skybox. Defaults to `rbxasset://sky/moon.jpg`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.MoonTextureId

The texture of the moon while using this skybox.


The texture asset ID for the moon while using this skybox. Defaults to
`rbxasset://sky/moon.jpg`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxBackContent

The image displayed on the back surface of the skybox.


The [Content](../datatypes/Content.md) image displayed on the back surface of the skybox.
Defaults to `rbxasset://textures/sky/sky512_bk.tex`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxBk

The URL link to a picture for the back surface of the sky.


The texture asset ID for the back surface of the skybox. Defaults to
`rbxasset://textures/sky/sky512_bk.tex`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxDn

Asset ID for the bottom surface of the skybox.


The texture asset ID for the bottom surface of the skybox. Defaults to
`rbxasset://textures/sky/sky512_dn.tex`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxDownContent

The image displayed on the bottom surface of the skybox.


The [Content](../datatypes/Content.md) image displayed on the bottom surface of the
skybox. Defaults to `rbxasset://textures/sky/sky512_dn.tex`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxFrontContent

The image displayed on the front surface of the skybox.


The [Content](../datatypes/Content.md) image displayed on the front surface of the skybox.
Defaults to `rbxasset://textures/sky/sky512_ft.tex`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxFt

Asset ID for the front surface of the skybox.


The texture asset ID for the front surface of the skybox. Defaults to
`rbxasset://textures/sky/sky512_ft.tex`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxLeftContent

The image displayed on the left surface of the skybox.


The [Content](../datatypes/Content.md) image displayed on the left surface of the skybox.
Defaults to `rbxasset://textures/sky/sky512_lf.tex`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxLf

Asset ID for the left surface of the skybox.


The texture asset ID for the left surface of the skybox. Defaults to
`rbxasset://textures/sky/sky512_lf.tex`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxOrientation

Angle of the skybox, in degrees, with rotation order of **Y**, **X**,
**Z**.


Changes the orientation of the skybox surfaces. This property takes a
[Vector3](../datatypes/Vector3.md) of degree values in the typical **XYZ** order, but
applies rotation **first** around the **Y** axis. After applying the Y
axis rotation, the orientation is applied to the **X** and **Z** axes to
allow for predictable control over complex movements. Your camera and
object orientation can affect how this rotation appears to be applied.

An easy way to script an orientation animation is to spin around the **Y**
axis (keeping the horizon level), then tilt this axis by setting **X** and
**Z** to a fixed value:

```lua
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")

local sky = Lighting:FindFirstChild("Sky")

local ROTATION_SPEED = 5  -- In degrees per second

RunService.Heartbeat:Connect(function(deltaTime)
	sky.SkyboxOrientation = Vector3.new(
		30,
		(sky.SkyboxOrientation.Y + ROTATION_SPEED * deltaTime) % 360,
		0
	)
end)
```

See [here](../../../environment/skybox.md#orientation) for further info
and limitations.


**Code Samples:** ["Skybox-Orientation"]

**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxRightContent

The image displayed on the right surface of the skybox.


The [Content](../datatypes/Content.md) image displayed on the right surface of the skybox.
Defaults to `rbxasset://textures/sky/sky512_rt.tex`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxRt

Asset ID for the right surface of the skybox.


The texture asset ID for the right surface of the skybox. Defaults to
`rbxasset://textures/sky/sky512_rt.tex`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxUp

Asset ID for the top surface of the skybox.


The texture asset ID for the top surface of the skybox. Defaults to
`rbxasset://textures/sky/sky512_up.tex`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SkyboxUpContent

The image displayed on the top surface of the skybox.


The [Content](../datatypes/Content.md) image displayed on the top surface of the skybox.
Defaults to `rbxasset://textures/sky/sky512_up.tex`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.StarCount

How many stars are shown in the skybox.


How many stars are shown in the skybox. Only works if
[CelestialBodiesShown](Sky.md) is `true`.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SunAngularSize

The perceived angular size of the sun while using this skybox, in degrees.


The perceived angular size of the sun while using this skybox, in degrees.
Defaults to `21` and is clamped to the range `[0, 60]`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SunTextureContent

The image displayed for the sun while using this skybox.


The [Content](../datatypes/Content.md) image displayed for the sun while using this
skybox. Defaults to `rbxasset://sky/sun.jpg`.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

### Sky.SunTextureId

The texture of the sun while using this skybox.


The texture asset ID for the sun while using this skybox. Defaults to
`rbxasset://sky/sun.jpg`.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#sky) — 21 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
