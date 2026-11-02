---
title: Shirt — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Shirt.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Shirt.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Shirt

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Shirt.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Displays a shirt texture on a [Humanoid](Humanoid.md) rig.


The `Shirt` object displays a shirt texture from Roblox on a [Humanoid](Humanoid.md)
rig. Shirts cover the torso and arms, and will take priority over a
[Pants](Pants.md) on the torso. To be visible, a `Shirt` must be a sibling of a
[Humanoid](Humanoid.md) and have its [ShirtTemplate](Shirt.md)
property set to an appropriate texture such as `rbxassetid://86896487`. The
shirt texture may be colorized using the [Clothing.Color3](Clothing.md) property.

Shirts are automatically loaded on [Player](Player.md) characters if their avatar
is wearing one.


**Inherits:** [Clothing](Clothing.md)

**Memory Category:** Instances

**Code Samples:** ["Shirt-Pants"]

## Properties

### Shirt.ShirtTemplate

Determines the texture of the [Shirt](Shirt.md).


The content ID link pointing to the shirt template hosted on Roblox.

This content ID is different than the website URL of the shirt. It can be
found by pasting the website URL of the shirt into the **ShirtTemplate**
property in Studio. Alternatively, [InsertService:LoadAsset()](InsertService.md) can
be used to insert the shirt into the workspace, for example:

```
local InsertService = game:GetService("InsertService")
local Workspace = game:GetService("Workspace")

local webURL = "https://www.roblox.com/catalog/1804747/White-Shirt"
local assetId = tonumber(string.match(webURL, "%d+") or 0)  -- Extract the number
local success, model = pcall(function()
	return InsertService:LoadAsset(assetId)
end)
if success then
	model.Parent = Workspace
end
```

See also [ShirtGraphic.Graphic](ShirtGraphic.md) for the image applied to T-shirts.


**Code Samples:** ["Shirt-Pants"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Shirt.ShirtTemplateContent

Specifies the asset URI of the shirt texture.


Specifies the shirt texture using an
[asset URI](../../../projects/assets/index.md#asset-uris). Although this
property uses Datatype.Content, it does not support [EditableImage](EditableImage.md)
objects.

Setting `ShirtTemplateContent` updates [Shirt.ShirtTemplate](Shirt.md);
likewise, setting `ShirtTemplate` updates this property. Both share the
same clothing texture data.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#shirt) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
