---
title: ShirtGraphic — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ShirtGraphic.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ShirtGraphic.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ShirtGraphic

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ShirtGraphic.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies a texture to the front surface of a character's torso, used to display
t-shirts.


The **ShirtGraphic** object applies a texture to the front surface of a
character's torso. It is used to display t-shirts.


**Inherits:** [CharacterAppearance](CharacterAppearance.md)

**Memory Category:** Instances

## Properties

### ShirtGraphic.Color3

Determines the colorization to be applied to the [ShirtGraphic](ShirtGraphic.md)
texture.


This property determines the colorization to be applied to the
[ShirtGraphic](ShirtGraphic.md) texture. It functions similarly to
[ImageLabel.ImageColor3](ImageLabel.md) except that it is applied to
[ShirtGraphic](ShirtGraphic.md) textures. This is useful for creating shirt graphics
that have many different color variations but share the same basic look.

See also:

- [Clothing.Color3](Clothing.md) which determines the colorization to be applied
  to the [Clothing](Clothing.md) texture


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### ShirtGraphic.Graphic

The content ID link pointing to the [ShirtGraphic](ShirtGraphic.md) texture hosted on
the Roblox website. This property sets the texture associated with a
t-shirt.


The content ID link pointing to the [ShirtGraphic](ShirtGraphic.md) texture hosted on
the Roblox website. This property sets the texture associated with a
t-shirt.

#### Finding the ID

This content ID is different than the website URL of the t-shirt. It can
be found by pasting the website URL of the t-shirt into the **Graphic**
property of the [ShirtGraphic](ShirtGraphic.md) in Roblox Studio, as Studio will
correct it. Alternatively [InsertService:LoadAsset()](InsertService.md) can be used to
insert the t-shirt into the workspace, for example:


**Code Samples:** ["ShirtGraphic-Graphic"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### ShirtGraphic.TextureContent

Specifies the asset URI of the t-shirt texture.


Specifies the t-shirt texture using an
[asset URI](../../../projects/assets/index.md#asset-uris). Although this
property uses Datatype.Content, it does not support [EditableImage](EditableImage.md)
objects.

Setting either `TextureContent` or [ShirtGraphic.Graphic](ShirtGraphic.md) updates
the other; both share the same texture data.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#shirtgraphic) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
