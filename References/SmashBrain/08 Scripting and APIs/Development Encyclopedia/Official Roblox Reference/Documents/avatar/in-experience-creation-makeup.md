---
title: In-experience creation for makeup — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/in-experience-creation-makeup.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/in-experience-creation-makeup.md
license: CC-BY-4.0 prose; MIT code samples
---

# In-experience creation for makeup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/in-experience-creation-makeup.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The following guide applies to creators who are familiar with scripting and Roblox Studio and intend to develop experiences that allow user-generated makeup assets.



You can publish an experience that allows players to create, customize, and purchase makeup assets in real time, in addition to [in-experience avatar body creation](in-experience-creation.md). When purchased, makeup assets save directly to the player's Roblox inventory.

Experience owners that implement in-experience makeup creation benefit from [Marketplace commissions](../marketplace/marketplace-fees-and-commissions.md#commissions) as the **publisher** of the makeup asset, while the player who creates it is the asset's **creator**.



Makeup assets created in-experience aren't listed on the Marketplace and can't be resold or traded.





Makeup is only supported on R15 characters with [MeshPart](../reference/engine/classes/MeshPart.md) heads. Before implementing in-experience makeup creation, familiarize yourself with [Avatar makeup](makeup/index.md), which covers authoring makeup assets in Studio. You can test in-experience makeup creation in Roblox's [Avatar Creator](https://www.roblox.com/games/124012682058672/Roblox-Avatar-Creator) demo.



## How to implement in-experience makeup creation

Use the following instructions and code references to prompt players to paint, assemble, and purchase makeup assets on their avatar's head.

Before getting started, familiarize yourself with the following:

- [Avatar creation tokens](in-experience-creation.md#generate-an-avatar-creation-token) — Experiences implementing makeup creation require at least one creation token whose creation type matches the makeup asset type you intend to create.
- API classes
  - [AvatarCreationService](../reference/engine/classes/AvatarCreationService.md) — Handles avatar asset creation prompting and validation.
  - [EditableImage](../reference/engine/classes/EditableImage.md) — Handles runtime creation and manipulation of textures.
  - [EditableMesh](../reference/engine/classes/EditableMesh.md) — Handles runtime manipulation of mesh geometry.
  - [WrapDeformer](../reference/engine/classes/WrapDeformer.md) — Handles runtime manipulation of invisible outer cage geometry that lets avatar characters equip [3D clothing and accessories](layered-accessories/index.md), including layered eyebrow and eyelash meshes.
  - [WrapTarget](../reference/engine/classes/WrapTarget.md) — Represents the binding between a cage mesh and a target mesh, and exposes texture-space conversion between the two.
  - [WrapTextureTransfer](../reference/engine/classes/WrapTextureTransfer.md) — Facilitates a decal, including a makeup decal, wrapping around a parent mesh based on its [WrapTarget](../reference/engine/classes/WrapTarget.md).

### Choose a single-asset or multi-asset flow

Makeup creation supports two prompts, depending on whether you're creating one makeup asset or compositing several layers into one outfit:

- [AvatarCreationService:PromptCreateAvatarAssetAsync()](../reference/engine/classes/AvatarCreationService.md) — Creates a single, individually-authored makeup asset. Pass one of the five supported [AvatarAssetType](../reference/engine/enums/AvatarAssetType.md) values: [FaceMakeup](../reference/engine/enums/AvatarAssetType.md), [LipMakeup](../reference/engine/enums/AvatarAssetType.md), or [EyeMakeup](../reference/engine/enums/AvatarAssetType.md) for a painted texture, or [EyebrowAccessory](../reference/engine/enums/AvatarAssetType.md) or [EyelashAccessory](../reference/engine/enums/AvatarAssetType.md) for a layered mesh accessory. The token's creation type must match the `assetType` you pass in.
- [AvatarCreationService:PromptCreateMakeupAsync()](../reference/engine/classes/AvatarCreationService.md) — Composites **two or more** makeup layers into a single purchasable outfit. Each layer supplies its own creation token and [AvatarAssetType](../reference/engine/enums/AvatarAssetType.md), plus a sort order for compositing, and the whole outfit shares one head color. If you only need to create one makeup asset, use `PromptCreateAvatarAssetAsync()` instead — `PromptCreateMakeupAsync()` requires at least two entries.

`PromptCreateMakeupAsync()` takes a list of makeup asset entries, where each entry includes:

- A creation token ID for that layer.
- The instance to create the asset from.
- The layer's `AvatarAssetType` as an [AvatarAssetType](../reference/engine/enums/AvatarAssetType.md).
- A sort order controlling compositing when multiple layers overlap.

It returns an `PromptCreateMakeupResult` for the outfit as a whole (`Success`, `PartialSuccess`, `CreationFailure`, `PermissionDenied`, `Timeout`, `NoUserInput`, or `UnknownFailure`), plus a per-asset result so you can tell which individual layers succeeded when the overall result is `PartialSuccess`.

### Generate an avatar creation token

Each makeup asset type requires its own [avatar creation token](../production/monetization/avatar-creation-token.md) whose creation type matches the [AvatarAssetType](../reference/engine/enums/AvatarAssetType.md) you pass to `PromptCreateAvatarAssetAsync()`, or matches each layer's asset type when using `PromptCreateMakeupAsync()`. Generate the required tokens before you build the submission entries, then copy each token ID for the server-side prompt.

[Upstream media: Select Token Type dropdown set to Eye Makeup, with a token](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-iec-makeup/Avatar-Creation-Token-Type-Makeup.png)

The steps that follow use projected painting on the player's head as the main path. If you instead paint an authoring head or another experience-owned mesh in its native UV space, follow [Move a texture between cage space and target space](#move-a-texture-between-cage-space-and-target-space), then rejoin the main path at [Create the decal and submit for creation](#create-the-decal-and-submit-for-creation).

### Paint a makeup texture on the player's head

Unlike painting on a net-new asset, you generally can't read an [EditableMesh](../reference/engine/classes/EditableMesh.md) directly off the local player's head to paint on — the head mesh is subject to the same permission model as other player-owned instances. The exception is when the experience owns the head mesh (for example, an experience-owned NPC or a body the experience itself created); in that case you can use [EditableMesh](../reference/engine/classes/EditableMesh.md) directly, the same way you would for [avatar body creation](in-experience-creation.md). Otherwise, prepare a [WrapTextureTransfer](../reference/engine/classes/WrapTextureTransfer.md) and use it as the projection target when drawing:

1. Call [WrapTextureTransfer:PrepareProjectionMeshDataAsync()](../reference/engine/classes/WrapTextureTransfer.md) to prepare and cache the projection mesh data for the player's head. This must complete before you make any projected draw or sample calls against that transfer. If the underlying head mesh changes, re-prepare the [WrapTextureTransfer](../reference/engine/classes/WrapTextureTransfer.md) before continuing to paint.
2. Pass the prepared [WrapTextureTransfer](../reference/engine/classes/WrapTextureTransfer.md) as the projection source to [DrawImageProjected()](../reference/engine/classes/EditableImage.md) or [SampleImageProjected()](../reference/engine/classes/EditableImage.md). These methods accept a [WrapTextureTransfer](../reference/engine/classes/WrapTextureTransfer.md) as an alternative to an [EditableMesh](../reference/engine/classes/EditableMesh.md), letting you paint directly against the player's actual head shape instead of a generic mesh.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-iec-makeup/Makeup-Texture-Paint-Projection.png)

```lua
local AssetService = game:GetService("AssetService")

-- Pass in a WrapTextureTransfer you've already created for the player's head.
local function paintMakeupLayer(textureTransfer: WrapTextureTransfer, brushConfig, projectionParams)
	local success, err = pcall(function()
		textureTransfer:PrepareProjectionMeshDataAsync()
	end)
	if not success then
		warn("Failed to prepare projection mesh data:", err)
		return
	end

	local makeupTexture = AssetService:CreateEditableImage()
	if not makeupTexture then
		warn("Not enough editable memory to create a makeup texture")
		return
	end

	makeupTexture:DrawImageProjected(textureTransfer, projectionParams, brushConfig)
	return makeupTexture
end
```

### Move a texture between cage space and target space

Painting directly on a player-owned head through a prepared [WrapTextureTransfer](../reference/engine/classes/WrapTextureTransfer.md), as described in [Paint a makeup texture on the player's head](#paint-a-makeup-texture-on-the-players-head), doesn't start in the head mesh's target UV space — the projection path works in the shared cage UV layout the whole time, so the result is already a cage-space texture ready to submit.

Cage/target conversion instead matters when you're working with an authoring head or an experience-owned mesh that you can paint directly in its own native target UV space:

- [WrapTarget:CreateTextureInTargetSpaceAsync()](../reference/engine/classes/WrapTarget.md) — Maps a reusable cage-space texture onto that mesh's target UV layout as an [EditableImage](../reference/engine/classes/EditableImage.md) you can edit.
- [WrapTarget:CreateTextureInCageSpaceAsync()](../reference/engine/classes/WrapTarget.md) — Maps the edited target-space texture back onto cage UV space as an [EditableImage](../reference/engine/classes/EditableImage.md) you can upload.

Use `CreateTextureInTargetSpaceAsync()` to bring a reusable cage-space makeup texture into that mesh's target space for editing, then use `CreateTextureInCageSpaceAsync()` to convert the edited result back to cage space before submitting it as a makeup asset.

For makeup, limit the cage-space conversion to the makeup region instead of the entire cage. Call [AvatarCreationService:GetValidationRules()](../reference/engine/classes/AvatarCreationService.md) and read `MakeupRules.WrapTextureTransferUVBounds`, which provides `MinBound` and `MaxBound` as [Vector2](../reference/engine/datatypes/Vector2.md) values. Pass them to `CreateTextureInCageSpaceAsync()` as `MinUVBounds` and `MaxUVBounds`. Without these options, the method derives bounds from the entire cage instead of using the makeup region. Each bound must be finite, and the maximum must be greater than the minimum on both axes.

```lua
local AvatarCreationService = game:GetService("AvatarCreationService")

local validationRules = AvatarCreationService:GetValidationRules()
local makeupBounds = validationRules.MakeupRules.WrapTextureTransferUVBounds

local cageSpaceTexture = wrapTarget:CreateTextureInCageSpaceAsync(targetSpaceTexture, {
	MinUVBounds = makeupBounds.MinBound,
	MaxUVBounds = makeupBounds.MaxBound,
})
```

### Create the decal and submit for creation

Face, lip, and eye makeup are painted textures, while eyebrows and eyelashes are individually authored layered mesh accessories, the same way as other [3D clothing and accessories](layered-accessories/index.md). Build each layer's submission entry accordingly:

- For a finished cage-space makeup texture as an [EditableImage](../reference/engine/classes/EditableImage.md), wrap it in a [Decal](../reference/engine/classes/Decal.md) with [AssetService:CreateDecalAsync()](../reference/engine/classes/AssetService.md), then parent the [WrapTextureTransfer](../reference/engine/classes/WrapTextureTransfer.md) you used to paint it to that [Decal](../reference/engine/classes/Decal.md).
- For an eyebrow or eyelash layer, use the authored [Accessory](../reference/engine/classes/Accessory.md) instance directly.

Combine the resulting instance with the matching token ID from [Generate an avatar creation token](#generate-an-avatar-creation-token), its asset type, and its layer order. The following sample takes those entries, of either kind, and automatically chooses the right API: [AvatarCreationService:PromptCreateAvatarAssetAsync()](../reference/engine/classes/AvatarCreationService.md) for a single entry, or [AvatarCreationService:PromptCreateMakeupAsync()](../reference/engine/classes/AvatarCreationService.md) when compositing two or more layers into one outfit.

Both prompts show the player a final confirmation screen before submitting the asset for creation and moderation.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-iec-makeup/Makeup-Creation-Publish-Prompt.png)

```lua
local AssetService = game:GetService("AssetService")
local AvatarCreationService = game:GetService("AvatarCreationService")

type MakeupEntry = {
	tokenId: string,
	instance: Instance,
	assetType: Enum.AvatarAssetType,
	sortOrder: number,
}

-- Face, lip, and eye makeup: wrap the finished texture in a Decal and parent the
-- WrapTextureTransfer used to paint it, as the Decal's only child.
local function createMakeupTextureEntry(
	tokenId: string,
	texture: EditableImage,
	textureTransfer: WrapTextureTransfer,
	assetType: Enum.AvatarAssetType,
	sortOrder: number
): MakeupEntry
	local decal = AssetService:CreateDecalAsync({
		TextureContent = Content.fromObject(texture),
	})
	decal.Face = Enum.NormalId.Front
	textureTransfer.Parent = decal

	return {
		tokenId = tokenId,
		instance = decal,
		assetType = assetType,
		sortOrder = sortOrder,
	}
end

-- Eyebrows and eyelashes: pass the authored layered mesh Accessory directly.
local function createMakeupAccessoryEntry(
	tokenId: string,
	accessory: Accessory,
	assetType: Enum.AvatarAssetType,
	sortOrder: number
): MakeupEntry
	return {
		tokenId = tokenId,
		instance = accessory,
		assetType = assetType,
		sortOrder = sortOrder,
	}
end

local function submitMakeupEntries(entries: {MakeupEntry}, player: Player, headColor: Color3?)
	local assetEntries = {}
	for _, entry in entries do
		table.insert(assetEntries, {
			TokenId = entry.tokenId,
			Instance = entry.instance,
			AvatarAssetType = entry.assetType,
			SortOrder = entry.sortOrder,
		})
	end

	if #assetEntries == 1 then
		local entry = assetEntries[1]
		local success, result, assetIdOrErrorMessage = pcall(function()
			return AvatarCreationService:PromptCreateAvatarAssetAsync(
				entry.TokenId,
				player,
				entry.Instance,
				entry.AvatarAssetType
			)
		end)

		if success and result == Enum.PromptCreateAssetResult.Success then
			print("Successfully uploaded with AssetId:", assetIdOrErrorMessage)
		else
			print("Makeup asset creation unsuccessful:", assetIdOrErrorMessage)
		end
	else
		local success, result, perAssetResults = pcall(function()
			return AvatarCreationService:PromptCreateMakeupAsync(player, assetEntries, headColor)
		end)

		if success and result == Enum.PromptCreateMakeupResult.Success then
			print("Successfully created makeup outfit")
		else
			print("Makeup outfit creation result:", result, perAssetResults)
		end
	end
end
```

## Handle moderation

After a makeup asset is created, it goes through moderation before it's safe to use in-experience.

- Listen for [AvatarAssetModerationCompleted](../reference/engine/classes/AvatarCreationService.md) to know when an individual makeup asset created with `PromptCreateAvatarAssetAsync()` finishes moderation.
- For a multi-layer outfit created with `PromptCreateMakeupAsync()`, `AvatarAssetModerationCompleted` still fires once for each individual makeup asset in the outfit, and [AvatarOutfitModerationCompleted](../reference/engine/classes/AvatarCreationService.md) additionally fires once for the outfit as a whole. Listen for both: use the per-asset event if you need to know the moderation result of a specific layer, and the outfit-level event to know when the entire look is safe to use in-experience.

Related: [Subject index](../../Indexes/avatar.md) · [Reference home](../../INDEX.md)
