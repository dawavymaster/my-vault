---
title: Pants — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Pants.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Pants.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Pants

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Pants.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Displays a Pants texture from the Roblox website to display on a
[Humanoid](Humanoid.md) rig.


The `Pants` object displays a pants texture from Roblox on a [Humanoid](Humanoid.md)
rig. Pants cover the torso and legs, and will be covered by a [Shirt](Shirt.md) on
the torso. To be visible, a `Pants` must be a sibling of a [Humanoid](Humanoid.md)
and have its [PantsTemplate](Pants.md) property set to an
appropriate texture such as `rbxassetid://86896501`. The pants texture may be
colorized using the [Clothing.Color3](Clothing.md) property.

Pants are automatically loaded on [Player](Player.md) characters if their avatar is
wearing one.


**Inherits:** [Clothing](Clothing.md)

**Memory Category:** Instances

**Code Samples:** ["Shirt-Pants"]

## Properties

### Pants.PantsTemplate

Determines the texture of the [Pants](Pants.md).


The content ID link pointing to the pants template hosted on Roblox.

This content ID is different than the website URL of the pants. It can be
found by pasting the website URL of the pants into the **PantsTemplate**
property in Studio. Alternatively, [InsertService:LoadAsset()](InsertService.md) can
be used to insert the pants into the workspace, for example:

```
local InsertService = game:GetService("InsertService")
local Workspace = game:GetService("Workspace")

local webURL = "https://www.roblox.com/catalog/1804739/Jeans"
local assetId = tonumber(string.match(webURL, "%d+") or 0)  -- Extract the number
local success, model = pcall(function()
	return InsertService:LoadAsset(assetId)
end)
if success then
	model.Parent = Workspace
end
```

For a [Shirt](Shirt.md) object's template, see [Shirt.ShirtTemplate](Shirt.md).


**Code Samples:** ["Shirt-Pants"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### Pants.PantsTemplateContent

Specifies the asset URI of the pants texture.


Specifies the pants texture using an
[asset URI](../../../projects/assets/index.md#asset-uris). Although this
property uses Datatype.Content, it does not support [EditableImage](EditableImage.md)
objects.

Setting either `PantsTemplateContent` or [Pants.PantsTemplate](Pants.md)
updates the other; both reflect the same texture.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pants) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
