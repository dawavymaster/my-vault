---
title: BodyColors — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyColors.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyColors.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyColors

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyColors.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

For a Humanoid character, the BodyColors will specify the colors for the
different body parts.


BodyColors is a utility object used by Roblox to load avatar body colors from
the website. Avatars that are loaded from the website will automatically have
a BodyColors object corresponding to said avatar's body color configuration.
When parented inside of a character with a [Humanoid](Humanoid.md), it will apply the
colors to each specified limb.


**Inherits:** [CharacterAppearance](CharacterAppearance.md)

**Memory Category:** Instances

## Properties

### BodyColors.HeadColor

Sets the color of the head, as a [BrickColor](../datatypes/BrickColor.md).


Sets the color of the head, as a [BrickColor](../datatypes/BrickColor.md).

Setting this will also set [BodyColors.HeadColor3](BodyColors.md).


**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.HeadColor3

Sets the color of the head, as a [Color3](../datatypes/Color3.md).


Sets the color of the head, as a [Color3](../datatypes/Color3.md).

Setting this will also set HeadColor to the closest [BrickColor](../datatypes/BrickColor.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.LeftArmColor

Sets the color of the left arm, as a [BrickColor](../datatypes/BrickColor.md).


Sets the color of the left arm, as a [BrickColor](../datatypes/BrickColor.md).

Setting this will also set BodyColors.LeftArmColor3


**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.LeftArmColor3

Sets the color of the left arm, as a [Color3](../datatypes/Color3.md).


Sets the color of the left arm, as a [Color3](../datatypes/Color3.md).

Setting this will also set LeftArmColor to the closest
[BrickColor](../datatypes/BrickColor.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.LeftLegColor

Sets the color of the left leg, as a [BrickColor](../datatypes/BrickColor.md).


Sets the color of the left leg, as a [BrickColor](../datatypes/BrickColor.md).

Setting this will also set [BodyColors.LeftLegColor3](BodyColors.md).


**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.LeftLegColor3

Sets the color of the left leg, as a [Color3](../datatypes/Color3.md).


Sets the color of the left leg, as a [Color3](../datatypes/Color3.md).

Setting this will also set LeftLegColor to the closest
[BrickColor](../datatypes/BrickColor.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.RightArmColor

Sets the color of the right arm, as a [BrickColor](../datatypes/BrickColor.md).


Sets the color of the right arm, as a [BrickColor](../datatypes/BrickColor.md).

Setting this will also set [BodyColors.RightArmColor3](BodyColors.md).


**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.RightArmColor3

Sets the color of the right arm, as a [Color3](../datatypes/Color3.md).


Sets the color of the right arm, as a [Color3](../datatypes/Color3.md).

Setting this will also set RightArmColor to the closest
[BrickColor](../datatypes/BrickColor.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.RightLegColor

Sets the color of the right leg, as a [BrickColor](../datatypes/BrickColor.md).


Sets the color of the right leg, as a [BrickColor](../datatypes/BrickColor.md).

Setting this will also set [BodyColors.RightLegColor3](BodyColors.md).


**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.RightLegColor3

Sets the color of the right leg, as a [Color3](../datatypes/Color3.md).


Sets the color of the right leg, as a [Color3](../datatypes/Color3.md).

Setting this will also set RightLegColor to the closest
[BrickColor](../datatypes/BrickColor.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.TorsoColor

Sets the color of the torso, as a [BrickColor](../datatypes/BrickColor.md).


Sets the color of the torso, as a [BrickColor](../datatypes/BrickColor.md).

Setting this will also set [BodyColors.TorsoColor3](BodyColors.md).


**Type:** BrickColor

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### BodyColors.TorsoColor3

Sets the color of the torso, as a [Color3](../datatypes/Color3.md).


Sets the color of the torso, as a [Color3](../datatypes/Color3.md).

Setting this will also set TorsoColor to the closest
[BrickColor](../datatypes/BrickColor.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodycolors) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
