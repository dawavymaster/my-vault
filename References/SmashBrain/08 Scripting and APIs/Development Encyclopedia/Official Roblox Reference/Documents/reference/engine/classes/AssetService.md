---
title: AssetService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AssetService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AssetService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A non-replicated service that handles asset-related queries to the Roblox web
API.


**AssetService** is a non-replicated service that handles asset-related
queries to the Roblox web API.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Properties

### AssetService.AllowInsertFreeAssets

Controls whether [AssetService:LoadAssetAsync()](AssetService.md) can load assets
that are not owned by the experience creator.


This property can only be modified in Studio's **Experience Settings** by
changing **Allow Loading Third Party Assets**.

When `false` (default), [AssetService:LoadAssetAsync()](AssetService.md) can only
load assets that meet one of the following:

- The asset must be **created or owned** by the game creator.
- The asset must be **shared** by the asset owner.
- The asset must be owned by Roblox.

When `true`, [AssetService:LoadAssetAsync()](AssetService.md) can additionally load
any public free asset on the Creator Store.


**Type:** boolean

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### AssetService:ComposeDecalAsync

Modifies an existing [Decal](Decal.md) to contain a composite PBR textures
created by layering the provided textures in the order they are provided
in the `layers` array. Textures layer based on the alpha value of the
color map.


Modifies an existing [Decal](Decal.md) to contain a composed texture derived
from one or more layered texture sets. Each set can include color,
roughness, metalness, and normal maps. Each layer in `layers` is
composited in the order they are provided, with the color map alpha
channel used to determine blending.

- There is a limit of 8 layers.
- Layering order is bottom-to-top: the first layer in the list provides
  the bottom-most textures.
- Each dictionary table should contain the following key-value pairs:
  - **ColorMap**: A [Content](../datatypes/Content.md) referencing a color (albedo)
    texture by assetId.
  - **RoughnessMap**: A [Content](../datatypes/Content.md) referencing a roughness texture
    by assetId.
  - **MetalnessMap**: A [Content](../datatypes/Content.md) referencing a metalness texture
    by assetId.
  - **NormalMap**: A [Content](../datatypes/Content.md) referencing a normal texture by
    assetId.
- `ColorMap` is mandatory in every layer. The ColorMap's alpha channel is
  used to control blending of the entire layer.
- `NormalMap`, `MetalnessMap`, `RoughnessMap` are optional. If omitted,
  this layer doesn't perform any blending for those maps.

Calling this method on a [Decal](Decal.md) that already has a pending
`ComposeDecalAsync` call in progress raises an error; wait for the first
call to resolve before issuing another on the same instance.


**Code Samples:** ["AssetService-ComposeDecalAsync"]

**Parameters**

- decal (`Decal`): A [Decal](Decal.md) instance that will be modified to contain a
representation of the layers. Any existing maps on this instance will
be cleared.


- layers (`Array`): An array of dictionary tables that maps PBR names to
[Content](../datatypes/Content.md) IDs.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

### AssetService:CreateAssetAsync

Uploads a new asset to Roblox from the given object.


Uploads a new asset to Roblox from the given object.

Currently, this method can only be used in locally loaded plugins and
uploads assets without prompting first.


**Code Samples:** ["AssetService-CreateAssetAsync"]

**Parameters**

- object (`Object`): The object to be created as an asset.


- assetType (`AssetType`): Currently supported types are:

- [AssetType.Model](../enums/AssetType.md) – with `object` as any valid [Instance](Instance.md)
  root.
- [AssetType.Plugin](../enums/AssetType.md) – with `object` as any valid
  [Instance](Instance.md) root.
- [AssetType.Mesh](../enums/AssetType.md) – with `object` as any valid
  [EditableMesh](EditableMesh.md) root.
- [AssetType.Image](../enums/AssetType.md) – with `object` as any valid
  [EditableImage](EditableImage.md) root.


- requestParameters (`Dictionary`): Options table containing asset metadata:

- `Name` – Name of the asset as a string. Defaults to `[object.Name]`.
- `Description` – Description of the asset as a string. Defaults to
  `"Created with AssetService:CreateAssetAsync"`.
- `CreatorId` – ID of the asset creator as a number. Defaults to the
  logged in Roblox Studio user for Plugin context. Required for Open
  Cloud Luau Execution context.
- `CreatorType` – [AssetCreatorType](../enums/AssetCreatorType.md) indicating the type of asset
  creator. Defaults to [AssetCreatorType.User](../enums/AssetCreatorType.md) in Plugin context.
  Required for Open Cloud Luau Execution context.
- `IsPackage` – Boolean value, only applicable to the
  [AssetType.Model](../enums/AssetType.md) type. Defaults to `true`.


**Returns**

- result (`Tuple`): The [CreateAssetResult](../enums/CreateAssetResult.md) and asset ID pair if successful.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate"]

### AssetService:CreateAssetVersionAsync

Uploads a new version for an existing asset from the given object.


Uploads a new version for an existing asset from the given object.

Currently, this method can only be used in locally loaded plugins and
uploads assets without prompting first.


**Code Samples:** ["AssetService-CreateAssetVersionAsync"]

**Parameters**

- object (`Object`): The object to be created as an asset.


- assetType (`AssetType`): Currently supported types are:

- [AssetType.Model](../enums/AssetType.md) – with `object` as any valid [Instance](Instance.md)
  root.
- [AssetType.Plugin](../enums/AssetType.md) – with `object` as any valid
  [Instance](Instance.md) root.
- [AssetType.Mesh](../enums/AssetType.md) – with `object` as any valid
  [EditableMesh](EditableMesh.md) root.
- [AssetType.Image](../enums/AssetType.md) – with `object` as any valid
  [EditableImage](EditableImage.md) root.


- assetId (`int64`): The ID of the asset for the new version.


- requestParameters (`Dictionary`): Options table containing asset metadata:

- `Name` – A `string`. Name of the asset. Default: object.Name.
- `Description` – A `string`. Description of the asset. Default:
  "Created with AssetService:CreateAssetAsync".
- `CreatorId` – A `number`. ID of the asset creator. Default: The
  logged in Roblox Studio user for Plugin context. Required for Open
  Cloud Luau Execution context.
- `CreatorType` – A [AssetCreatorType](../enums/AssetCreatorType.md). Type of asset creator.
  Default: [AssetCreatorType.User](../enums/AssetCreatorType.md) in Plugin context. Required
  for Open Cloud Luau Execution context.
- `IsPackage` – A `bool`. Only applicable to the
  [AssetType.Model](../enums/AssetType.md) type. Default: true.


**Returns**

- result (`Tuple`): The [CreateAssetResult](../enums/CreateAssetResult.md) and asset version number pair if
successful.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate"]

### AssetService:CreateDataModelContentAsync

Creates ephemeral, [DataModel](DataModel.md)-scoped content from the provided
content input.


Creates ephemeral, [DataModel](DataModel.md)-scoped content from the provided
content input.

If the server storage budget is exhausted during this call, the creation
will fail and the method will return
[CreateContentResult.StorageLimitExceeded](../enums/CreateContentResult.md) alongside an empty
[Content](../datatypes/Content.md) object.


**Parameters**

- content (`Content`): Reference to the input content. Currently, this only supports
[Content](../datatypes/Content.md) wrapping a [EditableMesh](EditableMesh.md) or
[EditableImage](EditableImage.md).


- options (`Dictionary?`): Optional dictionary containing configuration controls for the created
[DataModel](DataModel.md) content. Currently no controls are surfaced and this
parameter exists for future functionality.


**Returns**

- result (`Tuple`): A tuple containing an [CreateContentResult](../enums/CreateContentResult.md) indicating the
success or failure of the request, and the resulting
[DataModel](DataModel.md)-scoped [Opaque](../enums/ContentSourceType.md)
[Content](../datatypes/Content.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AssetService:CreateDecalAsync

Creates a new [Decal](Decal.md) object using the provided
[EditableImage](EditableImage.md) content maps.


Creates a new [Decal](Decal.md) object using the provided color and physically
based rendering (PBR) content maps. Each supported key sets the
corresponding [Decal](Decal.md) content property. All maps are optional
individually, but at least one must be provided; a color texture is not
required.

Use [Content.fromObject()](../datatypes/Content.md) to wrap a [EditableImage](EditableImage.md) for
each map. Asset IDs, URI-based content, and [Content.none](../datatypes/Content.md) are
not accepted. To use an image asset, first load it with
[AssetService:CreateEditableImageAsync()](AssetService.md), then wrap the returned
[EditableImage](EditableImage.md) with [Content.fromObject()](../datatypes/Content.md).

Omitted maps remain unset. All other [Decal](Decal.md) properties retain their
default values, and the returned decal has no parent. Set its
[Face](Decal.md) and parent it to a [BasePart](BasePart.md) to display it
on the desired face.

Unrecognized keys are ignored with a warning. The method raises an error
if no supported maps are provided, or if any supported key has a value
that is not [Content](../datatypes/Content.md) containing a [EditableImage](EditableImage.md).


**Parameters**

- content (`Dictionary`): Dictionary containing one or more of the following key-value pairs.
Each value must be a [Content](../datatypes/Content.md) object containing a
[EditableImage](EditableImage.md):

- `TextureContent` — The decal's color texture.
- `NormalMapContent` — The decal's normal map.
- `MetalnessMapContent` — The decal's metalness map.
- `RoughnessMapContent` — The decal's roughness map.


**Returns**

- result (`Decal`): A new [Decal](Decal.md) instance with the given maps from the `content`
parameter.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AssetService:CreateEditableImage

Creates a new [EditableImage](EditableImage.md).


Creates a new [EditableImage](EditableImage.md). By default, the resolution is set at
512&times;512, but you can specify a different size using the method's
option table.

If the device‑specific editable memory budget is exhausted, creation fails
and this method returns `nil`.


**Parameters**

- editableImageOptions (`Dictionary?`): Options table containing controls for the method:

- `Size` – A [Vector2](../datatypes/Vector2.md) that specifies the image's desired
  width and height.


**Returns**

- result (`EditableImage`): The new [EditableImage](EditableImage.md), or `nil` if the device-specific
editable memory budget is exhausted.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AssetService:CreateEditableImageAsync

Creates a new [EditableImage](EditableImage.md) object populated with the given image.


Creates a new [EditableImage](EditableImage.md) object populated with the given
texture. Non-asset texture IDs such as `rbxthumb://` are supported. If
using an image asset, it must be associated with and/or owned by a creator
of the experience, or it must have been created inside the experience. If
the device-specific editable memory budget is exhausted, creation will
fail and this method will return `nil`.

See the [EditableImage](EditableImage.md) documentation for special considerations
when using this API.


**Parameters**

- content (`Content`): Reference to asset content stored externally or as an object within
the place, wrapping a single value of one of the supported
[ContentSourceType](../enums/ContentSourceType.md) values.


- editableImageOptions (`Dictionary?`): Table containing options for the created [EditableImage](EditableImage.md).
Currently no options are available since resizing via
[Size](EditableImage.md) is not supported.


**Returns**

- result (`EditableImage`): A new [EditableImage](EditableImage.md) containing the provided image.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:CreateEditableMesh

Creates a new, empty [EditableMesh](EditableMesh.md).


Creates a new, empty [EditableMesh](EditableMesh.md). Vertices, triangles, and their
attributes can be added dynamically to it. If the device‑specific editable
memory budget is exhausted, creation will fail and this method will return
`nil`.


**Parameters**

- editableMeshOptions (`Dictionary?`): Table containing options for the created [EditableMesh](EditableMesh.md).
Currently no options are available since
[FixedSize](EditableMesh.md) will always be `false` for
empty editable meshes.


**Returns**

- result (`EditableMesh`): The new [EditableMesh](EditableMesh.md), or `nil` if the device-specific editable
memory budget is exhausted.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["DynamicGeneration"]

### AssetService:CreateEditableMeshAsync

Returns a new [EditableMesh](EditableMesh.md) object created from an existing mesh
content ID.


Returns a new [EditableMesh](EditableMesh.md) object created from an existing
[EditableMesh](EditableMesh.md) or mesh [Content](../datatypes/Content.md) ID. By default, an
[EditableMesh](EditableMesh.md) created from this method will be fixed size such that
mesh data can only be modified, not added nor removed. A fixed size
[EditableMesh](EditableMesh.md) consumes less memory and should be preferred when
possible.

If the device-specific editable memory budget is exhausted, creation will
fail and this method will return `nil`.

See the **Enabling for Published Experiences** and **Permissions**
sections of [EditableMesh](EditableMesh.md) for special considerations when using
this API.


**Parameters**

- content (`Content`): Reference to asset content stored externally or as an object within
the place, wrapping a single value of one of the supported
[ContentSourceType](../enums/ContentSourceType.md) values.


- editableMeshOptions (`Dictionary?`): Options table containing controls for the method:

- `FixedSize` – A `bool`. Default value is `true`, and the returned
  [EditableMesh](EditableMesh.md) will not allow you to add or remove vertices,
  only modify their values. Set to `false` if the ability to change
  the mesh topology is required, at the expense of using more memory.


**Returns**

- result (`EditableMesh`): The new [EditableMesh](EditableMesh.md) object.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:CreateMeshPartAsync

Creates a new [MeshPart](MeshPart.md) with a specified mesh ID and an optional
table of fidelity values.


This method creates a [MeshPart](MeshPart.md) with a specified
[CollisionFidelity](MeshPart.md),
[RenderFidelity](MeshPart.md), and
[FluidFidelity](MeshPart.md). Because
[MeshPart.MeshId](MeshPart.md) is read only, this method is for creating a mesh
with any mesh ID through scripts, without having to clone an existing
[MeshPart](MeshPart.md). It throws errors if creation fails.


**Parameters**

- meshContent (`Content`): Reference to asset content stored externally or as an object within
the place, wrapping a single value of one of the supported
[ContentSourceType](../enums/ContentSourceType.md) values.


- options (`Dictionary`): Options table containing one or more controls for the method:

- `CollisionFidelity` – The value of
  [CollisionFidelity](MeshPart.md) in the
  resulting part. Defaults to [CollisionFidelity.Default](../enums/CollisionFidelity.md) if the
  option is absent or the `options` table is `nil`.
- `RenderFidelity` – The value of
  [RenderFidelity](MeshPart.md) in the resulting
  part. Defaults to [RenderFidelity.Automatic](../enums/RenderFidelity.md) if the option is
  absent or the `options` table is `nil`.
- `FluidFidelity` – The value of
  [FluidFidelity](MeshPart.md) in the resulting part.
  Defaults to [FluidFidelity.Automatic](../enums/FluidFidelity.md) if the option is absent
  or the `options` table is `nil`.


**Returns**

- result (`MeshPart`): The new [MeshPart](MeshPart.md) with the specified mesh and fidelity settings
applied.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AssetService:CreatePlaceAsync

Clones a place through the given `templatePlaceID`.


Clones a place through the given `templatePlaceID` and returns the
[PlaceId](DataModel.md) of the new place, which you can use with
[TeleportService](TeleportService.md). The clone place displays within the inventory of
the place's creator with the given name and description.

Note that the template place must have template copying enabled through
place settings. You cannot use this method to clone places that you don't
own.

Frequent use of this API is not recommended, particularly if the created
places contain scripts, as updating the code in a large volume of places
quickly becomes infeasible. For user-generated worlds, consider
serializing user creations and saving them in [DataStores](DataStore.md)
instead.


**Parameters**

- placeName (`string`): Name of the new place.


- templatePlaceID (`int64`): [PlaceId](DataModel.md) of the place to clone.


- description (`string`): Description of the new place.


**Returns**

- result (`int64`): [PlaceId](DataModel.md) of the new place.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate"]

### AssetService:CreatePlaceInPlayerInventoryAsync

Clones a place through the given `templatePlaceID` and puts it into the
inventory of the given player.


This method was removed in release 471 and no longer functions; calling it
raises an error. It previously cloned the place identified by
`templatePlaceID` and placed the copy into the given player's inventory.
There is no direct replacement.


**Parameters**

- player (`Instance`): The [Player](Player.md) whose inventory receives the cloned place.


- placeName (`string`): Name for the new place.


- templatePlaceID (`int64`): [PlaceId](DataModel.md) of the place to clone.


- description (`string`): Description for the new place.


**Returns**

- result (`int64`): [PlaceId](DataModel.md) of the new place.


**Tags:** ["Yields"]

**Deprecation Message:** This method has been removed and is no longer functional.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate"]

### AssetService:CreateSurfaceAppearanceAsync

Creates a new [SurfaceAppearance](SurfaceAppearance.md) object using the provided content
maps.


Creates a new [SurfaceAppearance](SurfaceAppearance.md) object using the provided content
maps.

Currently, content only supports [EditableImage](EditableImage.md) and only content
maps can be specified, but functionality will expand to include asset IDs
as input. If you need to achieve this today, you can create an
[EditableImage](EditableImage.md) from an asset ID using the following:

[AssetService:CreateEditableImageAsync(Content.fromUri(uri))](AssetService.md)

Default values will be used for all other [SurfaceAppearance](SurfaceAppearance.md)
properties. Note that the [EditableImage](EditableImage.md) assigned to each map
cannot be reassigned or swapped after the [SurfaceAppearance](SurfaceAppearance.md) is
created.


**Code Samples:** ["AssetService-CreateSurfaceAppearanceAsync"]

**Parameters**

- content (`Dictionary`): Dictionary containing the following key-value pairs:

- `ColorMap` — A [Content](../datatypes/Content.md) object that contains the color
  map. Default is `nil`.
- `MetalnessMap` — A [Content](../datatypes/Content.md) object that contains the
  metalness map. If more than one channel is present, only the red
  channel is used. Default is `nil`.
- `NormalMap` — A [Content](../datatypes/Content.md) object that contains the normal
  map. Default is `nil`.
- `RoughnessMap` — A [Content](../datatypes/Content.md) object that contains the
  roughness map. If more than one channel is present, only the red
  channel is used. Default is `nil`.
- `EmissiveMask` — A [Content](../datatypes/Content.md) object that contains the
  emissive mask. If more than one channel is present, only the red
  channel is used. Default is `nil`.


**Returns**

- result (`SurfaceAppearance`): A new [SurfaceAppearance](SurfaceAppearance.md) instance with the given maps from the
`content` parameter.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### AssetService:GetAssetIdsForPackage

Returns an array of asset IDs that are contained in a specified package.


This deprecated method returns an array of asset IDs contained in the
specified package. Use
[GetAssetIdsForPackageAsync()](AssetService.md)
instead.


**Parameters**

- packageAssetId (`int64`): The asset ID of the package to query.


**Returns**

- result (`Array`): Asset IDs that are contained in a specified package.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** Use
`Class.AssetService:GetAssetIdsForPackageAsync()|GetAssetIdsForPackageAsync()`
instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:GetAssetIdsForPackageAsync

Returns an array of asset IDs that are contained in a specified package.


Returns an array of asset IDs that are contained in a specified package.


**Parameters**

- packageAssetId (`int64`): The asset ID of the package to query.


**Returns**

- result (`Array`): Asset IDs that are contained in a specified package.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:GetAudioMetadataAsync

Provides relevant metadata about a specific audio source.


Provides relevant metadata about a specific audio source (artist, title,
duration, type, etc.).


**Code Samples:** ["AssetService-GetAudioMetadataAsync"]

**Parameters**

- idList (`Array`): Array of asset or content IDs for which to retrieve metadata. Max
batch size is 30.


**Returns**

- result (`Array`): Array of dictionary tables in the same order as the request, where
each dictionary contains the following metadata for its asset/content:

- `AssetId` (string)

- `Title` (string)

- `Artist` (string)

- `Duration` (number) in seconds

- `AudioType` ([AudioSubType](https://create.roblox.com/docs/reference/engine/enums/AudioSubType.md%29)

Note that if an error occurs on fetching metadata for any of the
requested assets, for example the asset ID doesn't exist, its
dictionary table is still included in the returned array but it only
contains the `AssetId` field for reference purposes. Additionally, if
the `AudioType` cannot be determined for a given asset (perhaps
because it's private audio), the resulting dictionary will not contain
an `AudioType` entry.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:GetBundleDetailsAsync

Returns details of the contents of specified bundle.


This function returns details of the contents of the specified bundle.

If the bundle ID does not exist, it throws `HTTP 400 (Bad Request)`. If
`bundleId` is not convertible to an integer, it throws
`Unable to cast string to int64`.


**Code Samples:** ["getting-bundle-details"]

**Parameters**

- bundleId (`int64`): The ID of the specified bundle.


**Returns**

- result (`Dictionary`): Dictionary with the following key-value pairs containing details about
the specified bundle:

- `Id` — Bundle ID (same as passed `bundleId` argument)

- `Name` — Bundle name

- `Description` — Bundle description

- `BundleType` — String representing the [BundleType](../enums/BundleType.md), for
  example `"BodyParts"` or `"DynamicHead"`

- `Items` — Array of items in the bundle, each with details
  represented through the following keys:
  - `Id` — Item ID

  - `Name` — Item name

  - `Type` — Item type such as `"Asset"`

  - `AssetType` — String representing the [AvatarAssetType](../enums/AvatarAssetType.md)

  - `SupportsHeadShapes` — Whether the asset supports head shape
    swapping. Only present if `AssetType` is `"DynamicHead"`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:GetCreatorAssetID

Returns the UserId of the account who created the creationID asset.


The GetCreatorAssetID function returns the [Player.UserId](Player.md) of the
account who created the _creationID_ asset.

This member is broken and doesn't function correctly. Avoid using it.


**Parameters**

- creationID (`int64`): The asset ID to look up for creator information.


**Returns**

- result (`int64`): The [Player.UserId](Player.md) of the account that created the asset.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This item is deprecated and no longer functions correctly. Do not use it
for new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:GetGamePlacesAsync

Returns a [StandardPages](StandardPages.md) object which contains the name and
[PlaceId](DataModel.md) of places within the current experience.


Returns a [StandardPages](StandardPages.md) object which contains the name and
[PlaceId](DataModel.md) of places within the current experience.


**Code Samples:** ["AssetService-GetGamePlacesAsync1"]

**Returns**

- result (`Instance`): A [StandardPages](StandardPages.md) object whose pages contain the name and
[PlaceId](DataModel.md) of each place in the current
experience.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:LoadAssetAsync

Loads a [Model](Model.md) instance given its asset ID. This is the modern
replacement for [InsertService:LoadAsset()](InsertService.md) and supports loading
third-party assets.


Loads the latest version of an asset from the given `assetId` and returns
it wrapped in a [Model](Model.md). This method is the modern replacement for
[InsertService:LoadAsset()](InsertService.md) and
[InsertService:LoadAssetVersion()](InsertService.md) methods.

Calls to this function may fail if the asset does not exist, or if the
server providing the model is having problems. It is recommended to wrap
calls to this function in `pcall()` to handle potential errors.

```lua
local AssetService = game:GetService("AssetService")

local assetId = 257489726

local success, model = pcall(AssetService.LoadAssetAsync, AssetService, assetId)
if success and model then
	print("Model loaded successfully")
	model.Parent = workspace
else
	warn("Model failed to load:", model) -- 'model' will contain the error message
end
```

#### Script Sandbox Security

For enhanced security, the returned [Model](Model.md) is sandboxed by default
([Sandboxed](Model.md) is `true`) and has no script
[Capabilities](../enums/SecurityCapability.md). This prevents untrusted scripts
descending from the returned Model from running. To enable scripts in a
model you trust, you can manually grant a safe set of
[Capabilities](../enums/SecurityCapability.md) on the Model after loading.

#### Third-Party Asset Loading

Unlike [InsertService:LoadAsset()](InsertService.md), this method can load public
assets created by **third parties** (assets not owned by the experience
creator). To enable this functionality, toggle on **Allow Loading Third
Party Assets** in Studio's **Experience Settings**.

If this setting is disabled (which it is by default), `LoadAssetAsync`
will only load assets that are owned by the experience creator, behaving
identically to the old [InsertService:LoadAsset()](InsertService.md) security check.


**Parameters**

- assetId (`int64`): The asset ID number of the asset being loaded.


**Returns**

- result (`Instance`): A [Model](Model.md) instance containing the loaded asset.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["LoadUnownedAsset"]

### AssetService:PromptCreatePlatformContentAsync

Allows in-experience asset creation for users by prompting a publish
dialog.


Allows in-experience asset creation for users by prompting a publish
dialog. When called, it presents a dialog to the user, allowing them to
enter a name, description, and preview the asset. Upon submitting, it
saves the asset to the user's inventory. Can only be invoked on the server
side.


**Parameters**

- player (`Player`): The user who submits an asset creation.


- object (`Object`): The asset to be created. Currently can't contain scripts or nest
non-public assets.


- assetType (`AssetType`): The asset type. Currently can only be [AssetType.Model](../enums/AssetType.md).


**Returns**

- result (`Tuple`): The `PromptCreatePlatformContentResult` and asset ID pair if
successful.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate"]

### AssetService:PromptImportAnimationClipFromVideoAsync

Prompts the specified player to select and upload a video, which is then
converted into an [AnimationClip](AnimationClip.md).


Prompts the given `player` to select and upload a video on their own
client, then converts the uploaded video into an [AnimationClip](AnimationClip.md) and
returns it. The player must grant consent through the prompt before the
upload proceeds; if they decline or provide no input, the method resolves
with [AnimationClipFromVideoStatus.Cancelled](../enums/AnimationClipFromVideoStatus.md) and no clip.

This method can only be called from the server. The returned
[AnimationClipFromVideoStatus](../enums/AnimationClipFromVideoStatus.md) reports success or the reason
processing failed.


**Parameters**

- player (`Player`): The player who is prompted, on their own client, to select and upload
a video. The player's consent is required before the video is
uploaded.


- progressCallback (`Function`): A function that receives status updates (an
[AnimationClipFromVideoStatus](../enums/AnimationClipFromVideoStatus.md) value) while the video is uploaded
and processed.


**Returns**

- result (`Tuple`): A tuple containing an [AnimationClipFromVideoStatus](../enums/AnimationClipFromVideoStatus.md) describing
the outcome and, on success, the resulting [AnimationClip](AnimationClip.md)
(`nil` otherwise).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetManagement"]

### AssetService:SavePlaceAsync

Saves the state of the current place.


Saves the current state of the place. Keep in mind the following
guidelines and restrictions:

- This method only works for places that are created with
  [AssetService:CreatePlaceAsync()](AssetService.md) or that have the API enabled
  through the place's settings.
- This method overwrites the previous state of the place. To revert a
  save, publish an older version of the place.
- There are cases when saves can occur simultaneously in Studio and in
  multiple experience servers. The order of the saves happen in the order
  they are called.
- An active Team Create session in Studio blocks all saves from occurring.


**Parameters**

- requestParameters (`Dictionary?`): Optional dictionary that includes `SaveWithoutPublish`, a boolean
indicating whether to save with publish or without publish, and
`PlaceId`, the destination place ID to save over. An example usage
would be: AssetService:SavePlaceAsync({PlaceId = 1, SaveWithoutPublish
= true}). If PlaceId is not provided, the default behavior will save
over the current original place which is calling SavePlaceAsync. If
SaveWithoutPublish is not provided, the default behavior is
SaveWithoutPublish=false.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetCreateUpdate"]

### AssetService:SearchAudio

Finds audio assets matching a variety of search criteria.


This deprecated method finds audio assets matching a variety of search
criteria. Use [SearchAudioAsync()](AssetService.md)
instead.


**Code Samples:** ["printing-search-audio-result-titles"]

**Parameters**

- searchParameters (`AudioSearchParams`): A [AudioSearchParams](AudioSearchParams.md) object defining the search criteria such
as keyword, title, artist, audio type, and duration range.


**Returns**

- result (`AudioPages`): An [AudioPages](AudioPages.md) object containing the paginated results of the
audio search.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** Use `Class.AssetService:SearchAudioAsync()|SearchAudioAsync()` instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### AssetService:SearchAudioAsync

Finds audio assets matching a variety of search criteria.


Returns a [AudioPages](AudioPages.md) object containing the result of the given
search. Will not return fields with empty values.

Note that this method has a low HTTP request limit and can throw an error,
so it should always be wrapped in `pcall()` for error handling. Possible
error messages include:

<table>
  <thead>
	<tr>
		<th>Error Message</th>
		<th>Reason</th>
	</tr>
  </thead>
  <tbody>
	<tr>
		<td>HTTP 429 (Too Many Requests)</td>
		<td><code>Class.AssetService:SearchAudio()</code> has been called too many times.</td>
	</tr>
	<tr>
		<td>Unexpected type for data, expected array got null</td>
		<td>The keyword argument was filtered.</td>
	</tr>
  </tbody>
</table>


**Code Samples:** ["printing-search-audio-result-titles"]

**Parameters**

- searchParameters (`AudioSearchParams`): A [AudioSearchParams](AudioSearchParams.md) object defining the search criteria such
as keyword, title, artist, audio type, and duration range.


**Returns**

- result (`AudioPages`): An [AudioPages](AudioPages.md) object containing the paginated results of the
audio search.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#assetservice) — 25 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
