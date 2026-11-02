---
title: Avatar in-experience creation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/in-experience-creation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/in-experience-creation.md
license: CC-BY-4.0 prose; MIT code samples
---

# Avatar in-experience creation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/in-experience-creation.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The following guide applies to creators who are familiar with scripting and Roblox Studio and intend to develop experiences that allow user-generated avatar items.



You can publish an experience that allows players to create, customize, and purchase avatar bodies in real time, in addition to [in-experience makeup creation](in-experience-creation-makeup.md). When purchased, these custom items save directly to the player's Roblox inventory, allowing players to equip and wear them in other experiences.

Experience owners that implement in-experience avatar creation benefit from [Marketplace commissions](../marketplace/marketplace-fees-and-commissions.md#commissions) as the **publisher** of the avatar item, while the player who creates it is the item's **creator**. If an asset created in-experience is inspected, the item provides a link to the original experience it was created.

You can test in-experience creation in Roblox's [Avatar Creator](https://www.roblox.com/games/124012682058672/Roblox-Avatar-Creator) demo.



Avatar assets created in-experience are not listed on the Marketplace, and cannot be resold or traded.



## How to implement in-experience creation

Use the following instructions and code references to create your first in-experience avatar creation project. The following instructions uses a base body [Model](../reference/engine/classes/Model.md) that players can modify and customize before publishing.

Before getting started, familiarize yourself with the following:

- Avatar models — The following implementation requires importing a base body that meets Roblox's 15 part specifications. This [Model](../reference/engine/classes/Model.md) serves as a base for additional user customization and modification.
  - The base body must meet Roblox's [Avatar body guidelines](../marketplace/marketplace-policy.md#avatar-body-guidelines), including the minimum number of FACS control for facial rigging.
- [Avatar creation tokens](#generate-an-avatar-creation-token) — Experiences implementing avatar creation require at least one creation token. These tokens require Robux to purchase and allow you to set prices and other sale settings for purchases made in-experience.
- API classes
  - [AvatarCreationService](../reference/engine/classes/AvatarCreationService.md) — Handles avatar creation prompting and validation.
  - [EditableImage](../reference/engine/classes/EditableImage.md) — Handles runtime creation and manipulation of textures.
  - [EditableMesh](../reference/engine/classes/EditableMesh.md) — Handles runtime manipulation of mesh geometry.
  - [WrapDeformer](../reference/engine/classes/WrapDeformer.md) — Handles runtime manipulation of invisible outer cage geometry that allow avatar characters to equip [3D clothing](layered-accessories/index.md).

### Import a base body

The base body acts as the initial foundation which users can customize and edit. You can use your own [Model](../reference/engine/classes/Model.md), or import a custom asset with the [Importer](../studio/importer.md) and setup through [Avatar Setup](../avatar-setup/index.md).

Base bodies must adhere to Roblox's avatar specifications, and must include components such as the 15 [MeshPart](../reference/engine/classes/MeshPart.md) instances that make up 6 body parts: head, torso, left arm, left leg, right arm, and right leg, as well as other [avatar components](character-bodies/index.md#character-body-components).



If you have a single-mesh body, you can try using the [Avatar Auto Setup](../avatar-setup/index.md#avatar-auto-setup) to automatically add all the necessary avatar components.



For references and samples of properly configured avatar bodies, see [Avatar references](resources.md#references).

### Implement editing APIs

To develop a system where users can edit the [MeshPart](../reference/engine/classes/MeshPart.md) instances on an avatar in your experience for creation, use [EditableImage](../reference/engine/classes/EditableImage.md) for texture editing, [EditableMesh](../reference/engine/classes/EditableMesh.md) for mesh editing, and [WrapDeformer](../reference/engine/classes/WrapDeformer.md) for maintaining skinning and FACS data during mesh edits.

1.  After importing your base body, use the following script to set up your [EditableImages](../reference/engine/classes/EditableImage.md), [EditableMeshes](../reference/engine/classes/EditableMesh.md), and [WrapDeformers](../reference/engine/classes/WrapDeformer.md).

        ```lua
        local AssetService = game:GetService("AssetService")

        local function setupBodyPart(meshPart, wrapTarget)
        	-- Create and attach a WrapDeformer to the MeshPart
        	local wrapDeformer = Instance.new("WrapDeformer")
        	wrapDeformer.Parent = meshPart

        	-- Create an editable mesh for the wrap target's cage mesh
        	local cageEditableMesh: EditableMesh =
        		AssetService:CreateEditableMeshAsync(Content.fromUri(wrapTarget.CageMeshId), {
        			FixedSize = true,
        		})

        	-- Assign the cage mesh to the WrapDeformer
        	wrapDeformer:SetCageMeshContent(Content.fromObject(cageEditableMesh))
        end

        local function setupRigidMesh(meshPart)
        	-- Create an editable mesh from the original MeshPart
        	local editableMesh = AssetService:CreateEditableMeshAsync(Content.fromUri(meshPart.MeshId), {
        		FixedSize = true,
        	})

        	-- Generate a new MeshPart from the editable mesh
        	local newMeshPart = AssetService:CreateMeshPartAsync(Content.fromObject(editableMesh))

        	-- Copy size, position, and texture from the original MeshPart
        	newMeshPart.Size = meshPart.Size
        	newMeshPart.CFrame = meshPart.CFrame
        	newMeshPart.TextureContent = meshPart.TextureContent

        	-- Apply the new MeshPart back to the original
        	meshPart:ApplyMesh(newMeshPart)
        end

        local function setupMeshTexture(meshPart, textureIdToEditableImageMap)
        	-- If EditableImage already exists for this TextureID, resuse it rather than making a new one
        	if textureIdToEditableImageMap[meshPart.TextureID] then
        		meshPart.TextureContent =
        			Content.fromObject(textureIdToEditableImageMap[meshPart.TextureID])
        		return
        	end

        	-- Create a new EditableImage and apply it as the texture content
        	local editableImage = AssetService:CreateEditableImageAsync(Content.fromUri(meshPart.TextureID))
        	textureIdToEditableImageMap[meshPart.TextureID] = editableImage
        	meshPart.TextureContent = Content.fromObject(editableImage)
        end

        local function setupModel(model)
        	-- Map for reusing EditableImage instances by texture ID
        	local textureIdToEditableImageMap = {}
        	for _, descendant in model:GetDescendants() do
        		if not descendant:IsA("MeshPart") then
        			continue
        		end

        		-- Configure MeshPart based on WrapTarget presence
        		-- If WrapTarget is present, add a WrapDeformer child with an EditableMesh
        		-- Otherwise, apply EditableMesh to the MeshPart directly
        		local wrapTarget = descendant:FindFirstChildOfClass("WrapTarget")
        		if wrapTarget then
        			setupBodyPart(descendant, wrapTarget)
        		else
        			setupRigidMesh(descendant)
        		end

        		-- Configure the EditableImage for the MeshPart
        		setupMeshTexture(descendant, textureIdToEditableImageMap)
        	end
        end
        ```

2.  Create [EditableImage](../reference/engine/classes/EditableImage.md) tools that allow players to recolor, draw, or add stickers to your base body. You can leverage APIs in like [DrawImage()](../reference/engine/classes/EditableImage.md), [DrawRectangle()](../reference/engine/classes/EditableImage.md), [WritePixelsBuffer()](../reference/engine/classes/EditableImage.md).

    - For advanced transformations, [DrawImageTransformed()](../reference/engine/classes/EditableImage.md) allows you to specify position, rotation, and scale when drawing one EditableImage onto another. Similarly, [DrawImageProjected()](../reference/engine/classes/EditableImage.md) works much like [DrawImage()](../reference/engine/classes/EditableImage.md) but projects the drawn image properly if the [EditableImage](../reference/engine/classes/EditableImage.md) instance is used with a [MeshPart](../reference/engine/classes/MeshPart.md).

            ```lua
            local function recolorTexture(
            	meshPart: MeshPart,
            	color: Color3
            )
            	local bodyPartTexture = AssetService:CreateEditableImageAsync(meshPart.TextureID)
            	meshPart.TextureContent = Content.fromObject(bodyPartTexture)

            	bodyPartTexture:DrawRectangle(
            		Vector2.new(0, 0),
            		bodyPartTexture.Size,
            		color,
            		0,
            		Enum.ImageCombineType.Overwrite
            	)
            end

            local function applySticker(
            	meshPart: MeshPart,
            	textureCoordinate: Vector2,
            	stickerId: TextureId
            )
            	local bodyPartTexture = AssetService:CreateEditableImageAsync(meshPart.TextureID)
            	meshPart.TextureContent = Content.fromObject(bodyPartTexture)

            	local stickerTexture = AssetService:CreateEditableImageAsync(stickerId)
            	bodyPartTexture:DrawImage(textureCoordinate, stickerTexture, Enum.ImageCombineType.BlendSourceOver)
            end

            local function applyStickerProjected(
              meshPart: MeshPart,
              targetMesh: EditableMesh,
              stickerId: TextureId,
              raycastHitPos: Vector3
            )
              local bodyPartTexture = AssetService:CreateEditableImageAsync(meshPart.TextureID)

              local relativePos = meshPart.CFrame:PointToWorldSpace(raycastHitPos)
              local direction = (workspace.CurrentCamera.CFrame.Position - relativePos).Unit

              local projectionParams: ProjectionParams = {
                  Direction = meshPart.CFrame:VectorToObjectSpace(direction),
                  Position = meshPart.CFrame:PointToObjectSpace(relativePos),
                  Size = Vector3.new(1, 1, 1),
                  Up = meshPart.CFrame:VectorToObjectSpace(Vector3.new(0, 1, 0)),
              }

              local stickerTexture = AssetService:CreateEditableImageAsync(stickerId)
              local localBrushConfig: BrushConfig = {
                  Decal = stickerTexture,
                  ColorBlendType = Enum.ImageCombineType.BlendSourceOver,
                  AlphaBlendType = Enum.ImageAlphaType.Default,
                  BlendIntensity = 1,
                  FadeAngle = 90.0
              }

              bodyPartTexture:DrawImageProjected(targetMesh, projectionParams, localBrushConfig)
            end
            ```

3.  Using [WrapDeformer](../reference/engine/classes/WrapDeformer.md) and [EditableMesh](../reference/engine/classes/EditableMesh.md), create tools for editing mesh deformations on your body.

    1.  [WrapDeformer](../reference/engine/classes/WrapDeformer.md) handles the live deformations of the rendered [MeshPart](../reference/engine/classes/MeshPart.md) geometry while maintaining the underlying skinning and FACS data.
    2.  [EditableMesh](../reference/engine/classes/EditableMesh.md) allows you to modify the cage mesh that the [WrapDeformer](../reference/engine/classes/WrapDeformer.md) responds to.

        1.  Use [WrapDeformer:SetCageMeshContent()](../reference/engine/classes/WrapDeformer.md) to apply the [EditableMesh](../reference/engine/classes/EditableMesh.md) instance that represents the relevant cage mesh to the [WrapDeformer](../reference/engine/classes/WrapDeformer.md).
        2.  Use [EditableMesh](../reference/engine/classes/EditableMesh.md), such as [SetPosition()](../reference/engine/classes/EditableMesh.md), to deform vertices and edit the shape of the [MeshPart](../reference/engine/classes/MeshPart.md).

        ```lua
        local function deformBodyPart(
        	meshPart: MeshPart,
        	controlPointCenter: Vector3,
        	controlPointRadius: number,
        	controlPointDeformation: Vector3
        )
        	local wrapTarget = meshPart:FindFirstChildWhichIsA("WrapTarget")
        	local cageMeshId = wrapTarget.CageMeshId
        	local wrapDeformer = Instance.new("WrapDeformer")
        	wrapDeformer.Parent = meshPart

        	local cageEditableMesh = AssetService:CreateEditableMeshAsync(cageMeshId)
        	local verticesWithinSphere =
        		cageEditableMesh:FindVerticesWithinSphere(controlPointCenter, controlPointRadius)
        	for _, vertexId in verticesWithinSphere do
        		local vertexPosition = cageEditableMesh:GetPosition(vertexId)
        		cageEditableMesh:SetPosition(vertexId, vertexPosition + controlPointDeformation)
        	end

        	wrapDeformer:SetCageMeshContent(Content.fromObject(cageEditableMesh))
        end
        ```

### Create creation prompt

After setting up your base body and editing APIs, create a prompt for users to create and purchase from the experience using [AvatarCreationService:PromptCreateAvatarAsync()](../reference/engine/classes/AvatarCreationService.md).

```lua
export type BodyPartInfo = {
	bodyPart: Enum.BodyPart,
	instance: Instance --Folder with Created MeshParts
}
export type BodyPartList = {BodyPartInfo}

local function publishAvatar(bodyPartInstances: BodyPartList, player: Player, tokenId: string)
	local humanoidDescription = Instance.new("HumanoidDescription")
	for _, bodyPartInfo in bodyPartInstances do
		local bodyPartDescription = Instance.new("BodyPartDescription")
		bodyPartDescription.Instance = bodyPartInfo.instance
		bodyPartDescription.BodyPart = bodyPartInfo.bodyPart
		bodyPartDescription.Parent = humanoidDescription
	end

	local success, result, bundleIdOrErrorMessage, outfitId = pcall(function()
		return AvatarCreationService:PromptCreateAvatarAsync(tokenId, player, humanoidDescription)
	end)
	if success then
		if result == Enum.PromptCreateAvatarResult.Success then
			print("Successfully uploaded with BundleId: ", bundleIdOrErrorMessage)
      print("Successfully uploaded with OutfitId: ", outfitId)
		else
			print("Unsuccessfully uploaded with error message:", bundleIdOrErrorMessage)
		end
	else
		print("Avatar creation unsuccessful")
	end
end
```

[AvatarCreationService:PromptCreateAvatarAsync()](../reference/engine/classes/AvatarCreationService.md) takes a [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) parameter to represent the avatar intended for purchase or creation. For avatar creation, the character's [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) must
include new assets to be created for each of the 6 body parts
([Head](../reference/engine/enums/BodyPart.md),
[Torso](../reference/engine/enums/BodyPart.md),
[RightLeg](../reference/engine/enums/BodyPart.md),
[LeftLeg](../reference/engine/enums/BodyPart.md),
[RightArm](../reference/engine/enums/BodyPart.md),
[LeftArm](https://create.roblox.com/docs/reference/engine/enums/BodyPart.md%29). Optionally, it can also
include a new [Hair](../reference/engine/enums/AccessoryType.md) accessory.

To support this, the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) should include 6
[BodyPartDescription](../reference/engine/classes/BodyPartDescription.md) children. Each [BodyPartDescription.Instance](../reference/engine/classes/BodyPartDescription.md) property references a [Folder](../reference/engine/classes/Folder.md) which includes all of the [MeshPart](../reference/engine/classes/MeshPart.md) instances that make up the body part. For example, the `LeftArm` folder contains
`LeftHand`, `LeftUpperArm`, and `LeftLowerArm` [MeshParts](../reference/engine/classes/MeshPart.md).
The [BodyPartDescription.BodyPart](../reference/engine/classes/BodyPartDescription.md) property should also be set to
the relevant [BodyPart](../reference/engine/enums/BodyPart.md).

Each of the 15 [MeshPart](../reference/engine/classes/MeshPart.md) body parts must include:

- An [EditableImage](../reference/engine/classes/EditableImage.md).
- A [WrapDeformer](../reference/engine/classes/WrapDeformer.md) with an [EditableMesh](../reference/engine/classes/EditableMesh.md).

The provided [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) should not include any pre-existing asset IDs to represent body parts or accessories on the intended creation. On the other hand, the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) may include the humanoid scales of [BodyTypeScale](../reference/engine/classes/HumanoidDescription.md),
[HeadScale](../reference/engine/classes/HumanoidDescription.md),
[HeightScale](../reference/engine/classes/HumanoidDescription.md),
[WidthScale](../reference/engine/classes/HumanoidDescription.md), and
[ProportionScale](../reference/engine/classes/HumanoidDescription.md). Be mindful of
the scales that a base body is imported with so that they match the scales
provided to the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-iec/Avatar-Creation-Format.png)

#### Include accessories

If including an accessory, such as hair, the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md)
should include a child [AccessoryDescription](../reference/engine/classes/AccessoryDescription.md) where:

- The [AccessoryDescription.Instance](../reference/engine/classes/AccessoryDescription.md) property references
  the [Accessory](../reference/engine/classes/Accessory.md) instance.
- The [AccessoryDescription.AccessoryType](../reference/engine/classes/AccessoryDescription.md) property is
  set to the relevant [AccessoryType](../reference/engine/enums/AccessoryType.md).
  - In the case of including [AccessoryType.Hair](../reference/engine/enums/AccessoryType.md) in your creations, the [MeshPart](../reference/engine/classes/MeshPart.md) should include an [EditableImage](../reference/engine/classes/EditableImage.md). However, it should not include a [WrapDeformer](../reference/engine/classes/WrapDeformer.md) child but should include an [EditableMesh](../reference/engine/classes/EditableMesh.md) set on the [MeshPart](../reference/engine/classes/MeshPart.md) directly.

### Generate an avatar creation token

[AvatarCreationService:PromptCreateAvatarAsync()](../reference/engine/classes/AvatarCreationService.md) takes an **Avatar Creation Token ID** parameter. This token is the key for creations from your universe, and it is what you can use to set the price of avatar creation from your experience. For instructions and additional details on generating tokens, see [Avatar Creation Tokens](../production/monetization/avatar-creation-token.md).

After purchasing and generating your token, you can inspect the token in the Creator Hub to find the ID which you can then use for the [AvatarCreationService:PromptCreateAvatarAsync()](../reference/engine/classes/AvatarCreationService.md) API.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-iec/Avatar-Token-Id.png)

## Respond to players joining by attribution

Avatar bundles created in-experience include an attribution link to the original experience the avatar was created. If the avatar is inspected by another player, a prompt displays providing an option to visit the experience where the avatar was created.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/avatar-iec/Avatar-Creation-Attribution.png)

To handle players joining your experience using this attribution link, use [Player:GetJoinData()](../reference/engine/classes/Player.md) and parse the returned table for `GameJoinContext`.

`GameJoinContext` includes the following table values:

- `JoinSource` — [JoinSource](../reference/engine/enums/JoinSource.md)
  - A [Player](../reference/engine/classes/Player.md) joining your experience from this attribution link will have [JoinSource.CreatedItemAttribution](../reference/engine/enums/JoinSource.md) to indicate entry from a created item.
- `ItemType` — optional [AvatarItemType](../reference/engine/enums/AvatarItemType.md)
- `AssetId` — optional `string`
- `OutfitId` — optional `string`
- `AssetType` — optional [AssetType](../reference/engine/enums/AssetType.md)

Related: [Subject index](../../Indexes/avatar.md) · [Reference home](../../INDEX.md)
