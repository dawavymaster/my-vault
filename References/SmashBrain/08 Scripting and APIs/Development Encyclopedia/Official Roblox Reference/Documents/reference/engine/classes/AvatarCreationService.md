---
title: AvatarCreationService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AvatarCreationService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarCreationService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service to support developer avatar creators.


`AvatarCreationService` is a service that supports developer avatar creators,
providing methods that support the prompting of avatar creation from within
experiences.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### AvatarCreationService:AutoSetupAvatarAsync

Automatically sets up a custom [Model](Model.md) and/or avatar accessories.


Automatically sets up a custom [Model](Model.md) as an avatar asset. This
method returns a `string` generation ID which can be passed to
[LoadGeneratedAvatarAsync()](AvatarCreationService.md)
to load the generated avatar and return a [HumanoidDescription](HumanoidDescription.md) with
all the generated instances and properties. The load method can be called
on both the server and client, allowing the generated avatar to be loaded
in both places (on the client for previewing, and on the server for saving
the generated avatar to the player's inventory using
[PromptCreateAvatarAsync()](https://create.roblox.com/docs/reference/engine/classes/AvatarCreationService.md%29).

Auto-setup has specific model requirements and accepts certain
configurations of models. For more information, see
[Auto-setup requirements](../../../avatar-setup/auto-setup-requirements.md).

**Note**: this API requires the `Enable Mesh / Image APIs` setting to be
turned on under Content Settings for your experience.


**Code Samples:** ["AvatarCreationService-AutoSetupAvatarAsync"]

**Parameters**

- player (`Player`): The [Player](Player.md) that the avatar is being set up for.


- autoSetupParams (`Dictionary`): A table containing the arguments. Type:
`type AutoSetupAccessory = { AccessoryType: Enum.AccessoryType, IsLayered: bool, Instance: Model, } type AutoSetupParams = { Body: Model?, Accessories: {AutoSetupAccessory}, }`


- progressCallback (`Function?`): Optional callback function that will be invoked periodically with a
progressInfo table with the overall progress (from 0 to 1). Type:
`(progressInfo: { Progress: number }) -> ()`


**Returns**

- result (`string`): A unique identifier for the generated avatar.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService:GenerateAvatar2DPreviewAsync

Creates a 2D avatar preview and returns a `previewId`.


Creates a 2D avatar image preview, taking as input the FileId from
[PromptSelectAvatarGenerationImageAsync()](AvatarCreationService.md)
and an optional text prompt. It returns a `previewId` which can be passed
to
[LoadAvatar2DPreviewAsync()](AvatarCreationService.md)
to retrieve the preview image on the client. This API can only be used on
the game server.

**Note**: this API requires the `Enable Mesh / Image APIs` setting to be
turned on under Content Settings for your experience.


**Code Samples:** ["AvatarCreationService-GenerateAvatar2DPreviewAsync"]

**Parameters**

- avatarGeneration2dPreviewParams (`Dictionary`): A table of arguments for 2D preview generation. Type:
`avatarGeneration2dPreviewParams: {SessionId: string, FileId: string, TextPrompt: string?}`


- progressCallback (`Function?`): Optional callback function that will be invoked periodically with a
progressInfo table with the overall progress (from 0 to 1). Type:
`(progressInfo: { Progress: number }) -> ()`


**Returns**

- result (`string`): A string previewId


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService:GenerateAvatarAsync

Generates an avatar and returns a generationId.


Generate an avatar from a preview and return the generationId. The
[LoadGeneratedAvatarAsync()](AvatarCreationService.md)
method is then called to retrieve the generated
[HumanoidDescription](HumanoidDescription.md) avatar. This API can only be used on the game
server.

**Note**: this API requires the `Enable Mesh / Image APIs` setting to be
turned on under Content Settings for your experience.


**Code Samples:** ["AvatarCreationService-GenerateAvatarAsync"]

**Parameters**

- avatarGenerationParams (`Dictionary`): A table of arguments for generating an avatar. Type:
`avatarGenerationParams: {SessionId: string, PreviewId: string}`


- progressCallback (`Function?`): Optional callback function that will be invoked periodically with a
progressInfo table with the overall progress (from 0 to 1). Type:
`(progressInfo: { Progress: number }) -> ()`


**Returns**

- result (`string`): A string generationId.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService:GetBatchTokenDetailsAsync

Gets the avatar creation token details for a list of avatar creation
tokens at once.


Gets the avatar creation token details for a list of avatar creation
tokens at once (tokens are generated through the
[token creation](../../../production/monetization/avatar-creation-token.md)
process). Returns an array of avatar creation token details; each token
detail is a dictionary with the fields indicated in the example result
below:

```lua
{
	["Name"] = "string",
	["Description"] = "string",
	["UniverseId"] = 0,
	["CreatorId"] = 0,
	["CreatorType"] = Enum.CreatorType.User,
	["OnSale"] = true,
	["Price"] = 0,
	["OffSaleReasons"] = {
		"string",
	}
}
```


**Parameters**

- tokenIds (`Array`): The list of avatar creation token IDs to get details of.


**Returns**

- result (`Array`): Array of avatar creation token details as outlined above.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### AvatarCreationService:GetValidationRules

Gets data regarding rules that assets must abide by to pass UGC
validation.


Gets data regarding rules that assets must abide by to pass UGC
validation. Validation is an essential step before creating avatars and
there are various checks that occur, including mesh triangle limits,
texture sizes, body part size limits, attachment positions, and more.

The returned dictionary of validation rules takes the following form:

```
{
	["MeshRules"] = {
		["BodyPartMaxTriangles"] = {
			Enum.AssetType.DynamicHead: number,
			Enum.AssetType.LeftArm: number,
			Enum.AssetType.RightArm: number,
			Enum.AssetType.Torso: number,
			Enum.AssetType.LeftLeg: number,
			Enum.AssetType.RightLeg: number,
		},
			["AccessoryMaxTriangles"]: number,
			["MeshVertColor"]: Color3,
			["CageMeshMaxDistanceFromRenderMesh"]: number,
	},
	["TextureRules"] = {
		["MaxTextureSize"]: number,
	},
	["BodyPartRules"] = {
		[Enum.AssetType.DynamicHead] = {
			["Bounds"] = {
				["Classic"] = {
					["MinSize"]: Vector3,
					["MaxSize"]: Vector3,
			},
				["ProportionsSlender"] = {
					["MinSize"]: Vector3,
					["MaxSize"]: Vector3,
				},
				["ProportionsNormal"] = {
					["MinSize"]: Vector3,
					["MaxSize"]: Vector3,
				},
			},
			["SubParts"] = {
				["Head"] = {
					["NeckRigAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
					["FaceFrontAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
					["HatAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
					["HairAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
					["FaceCenterAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
				},
			},
		},
		[Enum.AssetType.LeftArm] = {
			["Bounds"] = {
				["Classic"] = {
					["MinSize"]: Vector3,
					["MaxSize"]: Vector3,
				},
				["ProportionsSlender"] = {
					["MinSize"]: Vector3,
					["MaxSize"]: Vector3,
				},
				["ProportionsNormal"] = {
					["MinSize"]: Vector3,
					["MaxSize"]: Vector3,
				},
			},
			["SubParts"] = {
				["LeftHand"] = {
					["LeftWristRigAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
					["LeftGripAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
				},
				["LeftUpperArm"] = {
					["LeftShoulderRigAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
					["LeftShoulderAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
						["LeftElbowRigAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
				},
				["LeftLowerArm"] = {
					["LeftElbowRigAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
					["LeftWristRigAttachment"] = {
						["LowerBound"]: Vector3,
						["UpperBound"]: Vector3,
					},
				},
			},
		},
		...
	},
	["AccessoryRules"] = {
		[Enum.AssetType.HairAccessory] = {
			["Attachments"] = {
				{
					["Size"]: Vector3,
					["Offset"]: Vector3,
					["Name"]: string,
				},
			},
			["RigidAllowed"]: boolean,
		},
		...
      	},
        ["MakeupRules"] = {
		["ReferenceCageMeshId"]: number,
		["WrapTextureTransferUVBounds"] = {
			["MinBound"]: Vector2,
            		["MaxBound"]: Vector2,
          	},
          	["ExcludeUVBounds"] = {
            		[Enum.AssetType.FaceMakeup] = {
              			["LeftEye"] = {
                			["MinBound"]: Vector2,
                			["MaxBound"]: Vector2,
              			},
              			["RightEye"] = {
                			["MinBound"]: Vector2,
                			["MaxBound"]: Vector2,
              			},
              			["Lips"] = {
                			["MinBound"]: Vector2,
                			["MaxBound"]: Vector2,
              			},
            		},
          	},
          	["IncludeUVBounds"] = {
			[Enum.AssetType.LipMakeup] = {
				["MinBound"]: Vector2,
				["MaxBound"]: Vector2,
		    	},
		    	[Enum.AssetType.EyeMakeup] = {
		      		["MinBound"]: Vector2,
		      		["MaxBound"]: Vector2,
		    	},
          	}
	}
}
```


**Returns**

- result (`Dictionary`): Dictionary of validation rules as detailed above.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

### AvatarCreationService:LoadAvatar2DPreviewAsync

Load an AvatarGeneration 2D preview on the client from a previewId.


Load an AvatarGeneration 2D preview as an [EditableImage](EditableImage.md) on the
client for the given previewId. This API can only be used on the client.

**Note**: this API requires the `Enable Mesh / Image APIs` setting to be
turned on under Content Settings for your experience.


**Code Samples:** ["AvatarCreationService-LoadAvatar2DPreviewAsync"]

**Parameters**

- previewId (`string`): Load the preview generated from
[GenerateAvatar2DPreviewAsync()](AvatarCreationService.md).


**Returns**

- result (`EditableImage`): An [EditableImage](EditableImage.md) containing the preview image.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService:LoadGeneratedAvatarAsync

Loads a generated avatar using an avatar generation ID.


Loads a generated avatar using an avatar generation ID, as returned by
[AutoSetupAvatarAsync()](AvatarCreationService.md)
or
[GenerateAvatarAsync()](AvatarCreationService.md).
The generated avatar will be returned as a [HumanoidDescription](HumanoidDescription.md)
with all the generated instances and properties. Mesh and texture assets
will be provided as [EditableMesh](EditableMesh.md) and [EditableImage](EditableImage.md)
objects, respectively, to allow continued editing of the generated avatar.

This method can be called on both the server and client, allowing the
generated avatar to be loaded in both places (on the client for
previewing, and on the server for saving the generated avatar to the
player's inventory using
[PromptCreateAvatarAsync()](https://create.roblox.com/docs/reference/engine/classes/AvatarCreationService.md%29).
Once the method has been invoked on both the client and server, the data
associated with the generation ID will be erased and subsequent calls to
his method with the same generation ID will fail.

**Note**: this API requires the `Enable Mesh / Image APIs` setting to be
turned on under Content Settings for your experience.


**Code Samples:** ["AvatarCreationService-LoadGeneratedAvatarAsync"]

**Parameters**

- generationId (`string`): A unique string that identifies the generated avatar, as returned by
[       AutoSetupAvatarAsync()](AvatarCreationService.md).


**Returns**

- result (`HumanoidDescription`): The [HumanoidDescription](HumanoidDescription.md) of the generated avatar, which
includes all the generated instances and properties.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService:PrepareAvatarForPreviewAsync

Prepares in-experience avatar for preview.


Triggers HSR generation and attachment point updating for in-experience
avatar previews. This allows for previewing of avatars created in
experience with layered clothing and accessories in the same way they will
appear when published through
[PromptCreateAvatarAsync()](AvatarCreationService.md).

When developers use [EditableMesh](EditableMesh.md) and [WrapDeformer](WrapDeformer.md) to
modify avatars before publishing, the original HSR data may not accurately
account for the new deformations. This method generates updated HSR data
and corrects attachment points based on the [WrapDeformer](WrapDeformer.md)
modifications, ensuring consistent preview and published avatar
appearance.


**Parameters**

- humanoidModel (`Model`): The [Model](Model.md) containing [MeshPart](MeshPart.md) children with
[WrapDeformer](WrapDeformer.md) instances that require HSR data updating for
preview.


**Returns**

- result (`()`): void


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### AvatarCreationService:PromptCreateAvatarAssetAsync

Prompts a [Player](Player.md) to purchase and create an avatar asset from an
[Instance](Instance.md).


Prompts a [Player](Player.md) to purchase and create an avatar asset from an
[Instance](Instance.md). The price of the creation is dictated by the price
attributed to the avatar creation token. This creation token is required
for the purchasing and creation of the asset and can be generated by
following the
[token creation](../../../production/monetization/avatar-creation-token.md)
process.

For accessory creation, the [Instance](Instance.md) is expected to include a new
accessory to be created. This includes the following types:
[Hat](../enums/AvatarAssetType.md), [Hair](../enums/AvatarAssetType.md),
[FaceAccessory](../enums/AvatarAssetType.md),
[NeckAccessory](../enums/AvatarAssetType.md),
[ShoulderAccessory](../enums/AvatarAssetType.md),
[FrontAccessory](../enums/AvatarAssetType.md),
[BackAccessory](../enums/AvatarAssetType.md),
[WaistAccessory](../enums/AvatarAssetType.md),
[TShirtAccessory](../enums/AvatarAssetType.md),
[ShirtAccessory](../enums/AvatarAssetType.md),
[PantsAccessory](../enums/AvatarAssetType.md),
[JacketAccessory](../enums/AvatarAssetType.md),
[SweaterAccessory](../enums/AvatarAssetType.md),
[ShortsAccessory](../enums/AvatarAssetType.md),
[DressSkirtAccessory](../enums/AvatarAssetType.md),
[EyebrowAccessory](../enums/AvatarAssetType.md), and
[EyelashAccessory](../enums/AvatarAssetType.md).

To support this, the [Instance](Instance.md) should be an [Accessory](Accessory.md)
instance or contain an [Accessory](Accessory.md) child instance. This should
include a [MeshPart](MeshPart.md) child instance which makes up the accessory.

The avatar asset [MeshPart](MeshPart.md) will also need to include:

- An [EditableImage](EditableImage.md).
- An [EditableMesh](EditableMesh.md).

If creating a layered clothing accessory such as a shirt, the
[MeshPart](MeshPart.md) should include a [WrapDeformer](WrapDeformer.md) with an
[EditableMesh](EditableMesh.md).

This method also supports [FaceMakeup](../enums/AvatarAssetType.md),
[LipMakeup](../enums/AvatarAssetType.md), and
[EyeMakeup](../enums/AvatarAssetType.md). For these types,
`assetInstance` must be a [Decal](Decal.md) whose [Decal.TextureContent](Decal.md)
references an [EditableImage](EditableImage.md), with exactly one
[WrapTextureTransfer](WrapTextureTransfer.md) child. The accessory and MeshPart requirements
above do not apply to these types.

Finally, the provided [AvatarAssetType](../enums/AvatarAssetType.md) should match the creation
type of the token and the type of asset for upload.


**Code Samples:** ["AvatarCreationService-PromptCreateAvatarAssetAsync"]

**Parameters**

- tokenId (`string`): The ID of a creation token. The token must be valid in that the
universe the method is called from is the same universe the token was
created for. Furthermore, the token creator must maintain ID
verification and
[Roblox Premium](https://www.roblox.com/premium/membership). To create
a token for utilization in this API, follow the
[token creation](../../../production/monetization/avatar-creation-token.md)
process. The token's creation type must match the
[AvatarAssetType](../enums/AvatarAssetType.md) passed in to the method.


- player (`Player`): The [Player](Player.md) intended to be presented with the creation prompt.


- assetInstance (`Instance`): The [Instance](Instance.md) of the avatar asset intended for creation.


- assetType (`AvatarAssetType`): The [AvatarAssetType](../enums/AvatarAssetType.md) of the expected creation. This must match
the creation type of the provided token.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- An [PromptCreateAssetResult](../enums/PromptCreateAssetResult.md) indicating the result of the
  creation prompt.

- A string result. In the case of
  [PromptCreateAssetResult.Success](../enums/PromptCreateAssetResult.md), this will indicate the asset
  ID. In the case of any failure enum, this will indicate the
  resultant error message.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

### AvatarCreationService:PromptCreateAvatarAsync

Prompts a [Player](Player.md) to purchase and create an avatar from a
[HumanoidDescription](HumanoidDescription.md).


Prompts a [Player](Player.md) to purchase and create an avatar from a
[HumanoidDescription](HumanoidDescription.md). The price of the creation is dictated by the
price attributed to the avatar creation token. This avatar creation token
is required for the purchasing and creation of the body and can be
generated by following the
[token creation](../../../production/monetization/avatar-creation-token.md)
process.

For avatar creation, the [HumanoidDescription](HumanoidDescription.md) is expected to
include new assets to be created for each of the 6 body parts
([Head](../enums/BodyPart.md), [Torso](../enums/BodyPart.md),
[RightLeg](../enums/BodyPart.md), [LeftLeg](../enums/BodyPart.md),
[RightArm](../enums/BodyPart.md), [LeftArm](https://create.roblox.com/docs/reference/engine/enums/BodyPart.md%29).
Optionally, it can also include a new [Hair](../enums/AccessoryType.md)
accessory.

To support this, the [HumanoidDescription](HumanoidDescription.md) should include 6
[BodyPartDescription](BodyPartDescription.md) children (one for each body part). For each,
the [BodyPartDescription.Instance](BodyPartDescription.md) property references a
[Folder](Folder.md) which includes all of the [MeshPart](MeshPart.md) instances which
make up the body part, for example a `LeftArm` folder which has
`LeftHand`, `LeftUpperArm`, and `LeftLowerArm` [MeshParts](MeshPart.md).
The [BodyPartDescription.BodyPart](BodyPartDescription.md) property should also be set to
the relevant [BodyPart](../enums/BodyPart.md).

Each body part [MeshPart](MeshPart.md) will also need to include:

- An [EditableImage](EditableImage.md).
- A [WrapDeformer](WrapDeformer.md) with an [EditableMesh](EditableMesh.md).

If including an accessory such as hair, the [HumanoidDescription](HumanoidDescription.md)
should include a child [AccessoryDescription](AccessoryDescription.md) where:

- The [AccessoryDescription.Instance](AccessoryDescription.md) property references the
  [Accessory](Accessory.md) instance.
- The [AccessoryDescription.AccessoryType](AccessoryDescription.md) property is set to the
  relevant [AccessoryType](../enums/AccessoryType.md).

Finally, the [HumanoidDescription](HumanoidDescription.md) should include the humanoid
scales of [BodyTypeScale](HumanoidDescription.md),
[HeadScale](HumanoidDescription.md),
[HeightScale](HumanoidDescription.md),
[WidthScale](HumanoidDescription.md), and
[ProportionScale](HumanoidDescription.md). Be mindful of
the scales that a base body is imported with so that they match the scales
provided to the [HumanoidDescription](HumanoidDescription.md).


**Code Samples:** ["AvatarCreationService-PromptCreateAvatarAsync"]

**Parameters**

- tokenId (`string`): The ID of an avatar creation token. The token must be valid in that
the universe the method is called from is the same universe the token
was created for. Furthermore, the token creator must maintain ID
verification and
[Roblox Premium](https://www.roblox.com/premium/membership). To create
a token for utilization in this API, follow the
[token creation](../../../production/monetization/avatar-creation-token.md)
process.


- player (`Player`): The [Player](Player.md) intended to be presented with the creation prompt.


- humanoidDescription (`HumanoidDescription`): The [HumanoidDescription](HumanoidDescription.md) of the avatar intended for creation.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- An [PromptCreateAvatarResult](../enums/PromptCreateAvatarResult.md) indicating the result of the
  creation prompt.

- A string result. In the case of
  [PromptCreateAvatarResult.Success](../enums/PromptCreateAvatarResult.md), this will indicate the
  bundle ID. In the case of any failure enum, this will indicate the
  resultant error message.

- A secondary optional string result. In the case of
  [PromptCreateAvatarResult.Success](../enums/PromptCreateAvatarResult.md), this will indicate the
  outfit ID. In the case of any failure enum, this will be `nil`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate", "Monetization"]

### AvatarCreationService:PromptCreateMakeupAsync

Prompts a [Player](Player.md) to create and publish a makeup look from multiple
makeup assets.


Prompts a [Player](Player.md) to create and publish a makeup look from two to
six makeup assets. For example, an in-experience creation tool can use
this method to let a player publish lip and face makeup together as a
single look. This method can only be called from the server and yields
until the operation completes.

Each asset requires a creation token for its asset type and the current
experience. See the
[token creation](../../../production/monetization/avatar-creation-token.md)
process. The input entries are checked before the prompt opens. Creation
token and user-generated content validation run while the prompt is
loading; the player can proceed with creation after validation succeeds.

For `FaceMakeup`, `LipMakeup`, and `EyeMakeup`, the asset instance must be
a [Decal](Decal.md) whose [Decal.TextureContent](Decal.md) references an
[EditableImage](EditableImage.md), with exactly one [WrapTextureTransfer](WrapTextureTransfer.md) child.

The overall [PromptCreateOutfitResult](../enums/PromptCreateOutfitResult.md) describes creation of the
look:

- [Success](../enums/PromptCreateOutfitResult.md) means all submitted
  assets and the makeup look were created.
- [PartialSuccess](../enums/PromptCreateOutfitResult.md) means at
  least one asset was created, but another asset or the makeup look
  composition failed. If the look was created, the second return value is
  its outfit ID; if composition failed, it is an error message instead.
- [CreationFailure](../enums/PromptCreateOutfitResult.md) means no
  assets were created, so no makeup look was created.

Inspect the per-asset results to determine which assets were created. Each
entry contains [Success](../enums/PromptCreateAssetResult.md) and an asset
ID, or [UploadFailed](../enums/PromptCreateAssetResult.md) without an
asset ID. If a failure occurs before asset uploads, the results array may
be empty.

For [PermissionDenied](../enums/PromptCreateOutfitResult.md),
[Timeout](../enums/PromptCreateOutfitResult.md), and
[NoUserInput](../enums/PromptCreateOutfitResult.md), only the result
enum is returned; variables assigned to the other return values receive
`nil`.

This method can raise an error for invalid input, request throttling, or
unexpected failures. Validation failures may raise an error or return
[UGCValidationFailed](../enums/PromptCreateOutfitResult.md)
with an error message and an empty per-asset results array. Use `pcall()`
to handle errors as well as checking the returned result enum.


**Parameters**

- player (`Player`): The [Player](Player.md) who receives the creation prompt and owns the
uploaded makeup look.


- makeupAssetEntries (`Array`): An array containing between two and six asset-entry dictionaries. Each
dictionary contains:

- `TokenId` (string) – The ID of a creation token valid for the
  current experience and the entry's `AvatarAssetType`.
- `Instance` ([Instance](https://create.roblox.com/docs/reference/engine/classes/Instance.md%29) – The makeup asset instance to upload.
- `AvatarAssetType` ([AvatarAssetType](https://create.roblox.com/docs/reference/engine/enums/AvatarAssetType.md%29) – The asset type.
  Supported types are [FaceMakeup](../enums/AvatarAssetType.md),
  [LipMakeup](../enums/AvatarAssetType.md),
  [EyeMakeup](../enums/AvatarAssetType.md),
  [EyebrowAccessory](../enums/AvatarAssetType.md), and
  [EyelashAccessory](../enums/AvatarAssetType.md).
- `SortOrder` (number) – The asset's ordering within the makeup look.


- thumbnailHeadColor (`Color3?`): Optional [Color3](../datatypes/Color3.md) for the head in the makeup look thumbnail.
If omitted, the default gray head color is used.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- An [PromptCreateOutfitResult](../enums/PromptCreateOutfitResult.md) indicating the overall creation
  outcome.

- A string containing the outfit ID when the makeup look is created,
  or an error message otherwise. This value is not returned for
  `PermissionDenied`, `Timeout`, or `NoUserInput`.

- An array of per-asset result dictionaries in the same order as the
  input entries. Each dictionary contains `Result`
  ([PromptCreateAssetResult](https://create.roblox.com/docs/reference/engine/enums/PromptCreateAssetResult.md%29) and, for successfully created
  assets, `AssetId` (string). This value is not returned for
  `PermissionDenied`, `Timeout`, or `NoUserInput`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate", "Monetization"]

### AvatarCreationService:PromptSelectAvatarGenerationImageAsync

Prompt the [Player](Player.md) to take a selfie and return the FileId.


Prompt the [Player](Player.md) to take a selfie and return the FileId of the
selfie. This FileId is then passed as an argument to
[GenerateAvatar2DPreviewAsync()](AvatarCreationService.md).
This API can only be used on the game server.

```lua
local AvatarCreationService = game:GetService("AvatarCreationService")

function promptSelectAvatarGenerationImage(player)
    local pcallSuccess, result = pcall(function()
        return AvatarCreationService:PromptSelectAvatarGenerationImageAsync(player)
    end)

    if not pcallSuccess then
        errName, errDesc = unpack(string.split(result, ": "))
        if errName == "SelfieConsentDenied" then
            warn("Player must accept consent to use feature.")
        else
            warn("Failed to prompt for image: ", errDesc)
        end
    end

    return result
end
```

On failure, the result string has the format
`ErrorName: Error description`, allowing the error type to be identified
programmatically.

<table>
<thead>
  <tr>
    <th>Error name</th>
    <th>Error description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>`SelfieConsentDenied`</td>
    <td>Selfie consent not accepted</td>
  </tr>
  <tr>
    <td>`QRTooManyRequests`</td>
    <td>Failure to generate QR url due to too many requests; please wait and try again later</td>
  </tr>
  <tr>
    <td>`MediaPermissionsDenied`</td>
    <td>Permissions not granted for taking photo</td>
  </tr>
  <tr>
    <td>`FeatureUnavailable`</td>
    <td>Feature not available for player</td>
  </tr>
  <tr>
    <td>`GenerationInProgress`</td>
    <td>Generation already in progress for player</td>
  </tr>
</tbody>
</table>


**Parameters**

- player (`Player`): The [Player](Player.md) to prompt for taking a selfie.


**Returns**

- result (`string`): A string FileId of the selfie on success, or an error string
describing the reason for failure.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["SensitiveInput"]

### AvatarCreationService:RequestAvatarGenerationSessionAsync

Request an AvatarGeneration session for a [Player](Player.md).


Request an AvatarGeneration session for a [Player](Player.md). Information
about the session is returned via the callback, including the SessionId
which is passed to the
[GenerateAvatar2DPreviewAsync()](AvatarCreationService.md)
and
[GenerateAvatarAsync()](AvatarCreationService.md)
methods. Additional session information includes allowed 2d preview
generations, allowed 3d avatar generations, and the session time. The
method returns a `Tuple` with an [RBXScriptConnection](../datatypes/RBXScriptConnection.md) and
estimated `waitTime`. The [RBXScriptConnection](../datatypes/RBXScriptConnection.md) allows canceling
a session request. The estimated `waitTime` is used to provide the player
an estimated time in seconds until the session will be ready. This API can
only be used on the game server.


**Code Samples:** ["AvatarCreationService-RequestAvatarGenerationSessionAsync"]

**Parameters**

- player (`Player`): The [Player](Player.md) to request an AvatarGeneration session for.


- callback (`Function`): Callback function that is invoked with a SessionInfo table, with
information about the session. Type:
`(SessionInfo: { SessionId: string, Allowed2DGenerations: number, Allowed3DGenerations: number, SessionTime: number }) -> ()`


**Returns**

- result (`Tuple`): A tuple containing a [RBXScriptConnection](../datatypes/RBXScriptConnection.md) that can be used
to cancel the session request and the estimated wait time in seconds.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService:ValidateUGCAccessoryAsync

Studio only. Runs UGC validation for an [AccessoryType](../enums/AccessoryType.md).


Studio only. Given a [Player](Player.md) and [Instance](Instance.md) for an
[AccessoryType](../enums/AccessoryType.md), determines if UGC validation passes.


**Parameters**

- player (`Player`): The [Player](Player.md) validation is completed for.


- accessory (`Instance`): The instance validation is run on.


- accessoryType (`AccessoryType`): The [AccessoryType](../enums/AccessoryType.md) the instance is expected to be.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- A boolean indicating if validation was successful for the accessory.
- An optional table of strings. This includes failure reasons if
  validation was unsuccessful; otherwise `nil` if validation was
  successful.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

### AvatarCreationService:ValidateUGCBodyPartAsync

Studio only. Runs UGC validation for an [BodyPart](../enums/BodyPart.md).


Studio only. Given a [Player](Player.md) and [Instance](Instance.md) for an
[BodyPart](../enums/BodyPart.md), determines if UGC validation passes. The `instance`
parameter is expected as a [Folder](Folder.md) in the following example format
with relevant [MeshParts](MeshPart.md):

- `LeftArm` ([Folder](https://create.roblox.com/docs/reference/engine/classes/Folder.md%29)
  - `R15ArtistIntent` ([Folder](https://create.roblox.com/docs/reference/engine/classes/Folder.md%29)
    - `LeftLowerArm` ([MeshPart](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29)
    - `LeftUpperArm` ([MeshPart](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29)
    - `LeftHand` ([MeshPart](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29)

However, if the expected `bodyPart` is [BodyPart.Head](../enums/BodyPart.md), the function
takes a singular `Head` [MeshPart](MeshPart.md) directly.


**Parameters**

- player (`Player`): The [Player](Player.md) validation is completed for.


- instance (`Instance`): The instance validation is run on.


- bodyPart (`BodyPart`): [BodyPart](../enums/BodyPart.md) the instance is expected to be.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- A boolean indicating if validation was successful for the body part.
- An optional table of strings. This includes failure reasons if
  validation was unsuccessful; otherwise `nil` if validation was
  successful.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

### AvatarCreationService:ValidateUGCFullBodyAsync

Studio only. Runs UGC validation for a whole body.


Studio only. Given a [Player](Player.md) and [HumanoidDescription](HumanoidDescription.md), all
instances in the [HumanoidDescription](HumanoidDescription.md) will be validated.

The [HumanoidDescription](HumanoidDescription.md) is expected to include instances set on
[BodyPartDescription](BodyPartDescription.md) children for each of the six required
[BodyPart](../enums/BodyPart.md) values. Optionally, it can include instances set on
[AccessoryDescription](AccessoryDescription.md) children for any supported
[AccessoryType](../enums/AccessoryType.md).


**Parameters**

- player (`Player`): The [Player](Player.md) validation is completed for.


- humanoidDescription (`HumanoidDescription`): [HumanoidDescription](HumanoidDescription.md) representing the body that validation is
run on.


**Returns**

- result (`Tuple`): A tuple containing, in order:

- A boolean indicating if validation was successful for the body.
- An optional table of strings. This includes failure reasons if
  validation was unsuccessful; otherwise `nil` if validation was
  successful.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

## Events

### AvatarCreationService.AvatarAssetModerationCompleted

Fires when an in-experience-created avatar asset's moderation status has
been updated from pending.


Fires when an in-experience-created avatar asset's moderation status has
been updated from pending. This event provides a streamlined way to know
when an avatar asset created through
[PromptCreateAvatarAssetAsync()](AvatarCreationService.md)
has completed the moderation process and is ready for use in-experience.

Note that this event only fires for avatar assets created within the
current experience and will trigger when the [ModerationStatus](../enums/ModerationStatus.md)
changes from [NotReviewed](../enums/ModerationStatus.md) to any other
status. The event fires on the client only.


**Code Samples:** ["AvatarCreationService-AvatarAssetModerationCompleted"]

**Parameters**

- assetId (`int64`): The asset ID of the asset that has completed moderation.


- moderationStatus (`ModerationStatus`): The final [ModerationStatus](../enums/ModerationStatus.md) result after moderation completed.


**Security:** None

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService.AvatarModerationCompleted

Fires when an in-experience-created avatar's moderation status has been
updated from pending.


Fires when an in-experience-created avatar's moderation status has been
updated from pending. This event provides a streamlined way to know when
an avatar created through
[PromptCreateAvatarAsync()](AvatarCreationService.md)
has completed the moderation process and is ready for use in-experience.

Note that this event only fires for avatars created within the current
experience and will trigger when the [ModerationStatus](../enums/ModerationStatus.md) changes from
[NotReviewed](../enums/ModerationStatus.md) to any other status. The
event fires on the client only.
[GetOutfitDetailsAsync](AvatarEditorService.md)
can be used on the server to verify the current moderation status if
needed.


**Parameters**

- outfitId (`int64`): The outfit ID of the avatar that has completed moderation.


- moderationStatus (`ModerationStatus`): The final [ModerationStatus](../enums/ModerationStatus.md) result after moderation completion.


**Deprecation Message:** This event is deprecated. Use
`Class.AvatarCreationService.AvatarOutfitModerationCompleted` instead; the
replacement event supports avatar outfits and other in-experience-created
outfit types.


**Security:** None

**Capabilities:** ["DynamicGeneration"]

### AvatarCreationService.AvatarOutfitModerationCompleted

Fires on the client when moderation completes for an in-experience-created
outfit.


Fires on the client when an in-experience-created outfit's moderation
status changes from [NotReviewed](../enums/ModerationStatus.md) to
another status. Use this event for any in-experience-created outfit type.
Current outfit creation flows include
[PromptCreateAvatarAsync()](AvatarCreationService.md).
Future in-experience outfit types will use this event as well
([AvatarModerationCompleted](AvatarCreationService.md)
is deprecated).

Use `outfitType` to determine the kind of outfit that completed
moderation. This event is informational: an outfit cannot be used until
its moderation status permits it.


**Parameters**

- outfitId (`int64`): The outfit ID of the outfit that has completed moderation.


- moderationStatus (`ModerationStatus`): The final [ModerationStatus](../enums/ModerationStatus.md) result after moderation completion.


- outfitType (`OutfitType`): The [OutfitType](../enums/OutfitType.md) of the moderated outfit.


**Security:** None

**Capabilities:** ["DynamicGeneration"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#avatarcreationservice) — 19 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
