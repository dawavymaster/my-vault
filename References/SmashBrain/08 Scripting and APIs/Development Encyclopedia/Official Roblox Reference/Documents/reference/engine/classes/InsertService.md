---
title: InsertService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/InsertService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InsertService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InsertService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InsertService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to insert assets from the Roblox website.


InsertService is used to insert assets from the Roblox website, typically the
[LoadAsset](InsertService.md) function.

To load an asset, it must be accessible by the creator of the experience
loading it, which can be either a user or group. Should an experience be
uploaded by a different creator, the asset data would not be accessible. See
the [LoadAsset()](InsertService.md) method for more details on
this security check. Note that you should **not** use this service for loading
API keys or other secrets. Use [HttpService:GetSecret()](HttpService.md) instead.

#### See Also

- [AssetService](AssetService.md), which can provide information about assets you might
  want to load using InsertService


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Properties

### InsertService.AllowInsertFreeModels

Indicates whether ''Free Models'' can be inserted into the game.


The AllowInsertFreeModels property toggles whether ''Free Models'' can be
inserted into the game, regardless of whether the place owner owns the
asset.


**Type:** boolean

**Tags:** ["NotReplicated", "NotBrowsable", "Deprecated"]

**Deprecation Message:** This item was never released. Do not use it in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LoadUnownedAsset"]

## Methods

### InsertService:ApproveAssetId

Deprecated. Accepts an asset ID for InsertService approval; calling it has
no effect.


Deprecated. Accepts an asset ID that was once used to approve assets for
[InsertService](InsertService.md). Calling it has no effect. Retained only for
backward compatibility; do not use it in new work.


**Parameters**

- assetId (`int64`): The ID of the asset.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:ApproveAssetVersionId

Deprecated. Accepts an asset version ID for InsertService approval;
calling it has no effect.


Deprecated. Accepts an asset version ID that was once used to approve
assets for [InsertService](InsertService.md). Calling it has no effect. Retained only
for backward compatibility; do not use it in new work.


**Parameters**

- assetVersionId (`int64`): The version ID of the asset.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:CreateMeshPartAsync

Creates a new [MeshPart](MeshPart.md) with specified fidelity values.


Creates a new [MeshPart](MeshPart.md) with specified
[CollisionFidelity](MeshPart.md) and
[RenderFidelity](MeshPart.md). Because
[MeshPart.MeshId](MeshPart.md) is read only, this is the way to create a
[MeshPart](MeshPart.md) through scripts without having to clone an existing one.
It throws errors if creation fails.


**Parameters**

- meshId (`ContentId`): Mesh asset ID.


- collisionFidelity (`CollisionFidelity`): Set [MeshPart.CollisionFidelity](MeshPart.md).


- renderFidelity (`RenderFidelity`): Set [MeshPart.RenderFidelity](MeshPart.md).


**Returns**

- result (`MeshPart`): New [MeshPart](MeshPart.md) instance.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### InsertService:GetBaseCategories

**Returns**

- result (`Array`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This item is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:GetBaseSets

Returns an array of dictionaries, containing information about various
Roblox approved sets.


Returns an array of dictionaries, containing information about various
Roblox approved sets.


**Returns**

- result (`Array`): An array of dictionaries containing information about Roblox-approved
sets.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** [Sets have been removed](https://devforum.roblox.com/t/sunsetting-sets/189402)
from Roblox.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:GetCollection

Returns the most recently uploaded models in the specified category.


Returns the most recently uploaded models in the specified category.


**Code Samples:** ["InsertService-GetCollection1"]

**Parameters**

- categoryId (`int64`): The ID of the set (category) to retrieve models from.


**Returns**

- result (`Array`): An array of the most recently uploaded models in the specified set.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** [Sets have been removed](https://devforum.roblox.com/t/sunsetting-sets/189402)
from Roblox.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:GetFreeDecals

Retrieves a list of free Decals from the Catalog.


**Code Samples:** ["InsertService-GetFreeDecals1"]

**Parameters**

- searchText (`string`): String used to search for free decals in the Catalog.


- pageNum (`int`): The page number in the Catalog to return.


**Returns**

- result (`Array`): A single table (of returned free decals) wrapped in a table.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** Use `Class.InsertService:GetFreeDecalsAsync()|GetFreeDecalsAsync()`
instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### InsertService:GetFreeDecalsAsync

Retrieves a list of free Decals from the Catalog.


The GetFreeDecalsAsync function retrieves a list of free
[Decals](Decal.md) from the Catalog. The return type for this method is
very odd, as it returns a single table wrapped in a table.

The best way to explain it is to show a visual of the array returned:

```lua
[1] = {
	CurrentStartIndex = 1, -- This can vary depending on the page you input.
	TotalCount = 21, -- Always 21.
	Results = {
		-- All parameters here are pseudo. They can vary depending on the asset.
		[1] = {
			Name = "Asset Name",
			AssetId = 0000000,
			AssetVersionId = 0000000,
			CreatorName = "Roblox",
		},
		-- [2], [3], and so on... up to [21]
	},
}
```

An example for iterating over this list has been provided at the bottom of
this page.

Additionally, if you want to insert [Models](Model.md) instead, you can
use the [InsertService:GetFreeModelsAsync()](InsertService.md) function.

_Note:_ The page argument starts at 0. So Page 1 = 0, Page 2 = 1, etc.


**Code Samples:** ["InsertService-GetFreeDecals1"]

**Parameters**

- searchText (`string`): String used to search for free decals in the Catalog.


- pageNum (`int`): The page number in the Catalog to return.


**Returns**

- result (`Array`): A single table (of returned free decals) wrapped in a table.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### InsertService:GetFreeModels

Retrieves a list of Free Models from the Catalog.


**Code Samples:** ["InsertService-GetFreeModels1"]

**Parameters**

- searchText (`string`): String used to search for free models in the Catalog.


- pageNum (`int`): The page number in the Catalog to return.


**Returns**

- result (`Array`): A single table (of returned free models) wrapped in a table.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** Use `Class.InsertService:GetFreeModelsAsync()|GetFreeModelsAsync()`
instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### InsertService:GetFreeModelsAsync

Retrieves a list of Free Models from the Catalog.


The GetFreeModelsAsync function retrieves a list of Free
[Models](Model.md) from the Catalog. The return type for this method is
very odd, as it returns a single table wrapped in a table.

The best way to explain it is to show a visual of the array returned:

```lua
[1] = {
	CurrentStartIndex = 1, -- This can vary depending on the page you input.
	TotalCount = 21, -- Always 21.
	Results = {
		-- All parameters here are pseudo. They can vary depending on the asset.
		[1] = {
			Name = "Asset Name",
			AssetId = 0000000,
			AssetVersionId = 0000000,
			CreatorName = "Roblox",
    		}
    		-- [2], [3], and so on... up to [21]
    	}
}
```

An example for iterating over this list has been provided at the bottom of
this page.

Additionally, if you would like to insert free [Decals](Decal.md), you
can use the [InsertService:GetFreeDecalsAsync()](InsertService.md) function.


**Code Samples:** ["InsertService-GetFreeModels1"]

**Parameters**

- searchText (`string`): String used to search for free decals in the Catalog.


- pageNum (`int`): The page number in the Catalog to return.


**Returns**

- result (`Array`): A single table (of returned free models) wrapped in a table.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### InsertService:GetLatestAssetVersionAsync

Returns the latest AssetVersionId of an asset for assets created by the
place creator. Can be used in combination with
[InsertService:LoadAssetVersion()](InsertService.md) to load the latest version of a
model, even if it gets updated while the game is running.


Returns the latest AssetVersionId of an asset for assets created by the
place creator. Can be used in combination with
[InsertService:LoadAssetVersion()](InsertService.md) to load the latest version of a
model, even if it gets updated while the game is running.


**Parameters**

- assetId (`int64`): The ID of the asset to retrieve the latest version for.


**Returns**

- result (`int64`): The latest asset version ID for the specified asset.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AssetRead"]

### InsertService:GetUserCategories

**Parameters**

- userId (`User`): 

**Returns**

- result (`Array`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This item is deprecated. Do not use it for new work.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:GetUserSets

Returns an array of dictionaries, containing information about sets owned
by the user.


Returns an array of dictionaries, containing information about sets owned
by the user. This includes

- Sets the user is subscribed to.
- Sets that the user created.
- A single set containing the models created by the user.
- A single set containing the decals created by the user.

Note:

- All values in the dictionaries are
  <a href="../../../luau/strings.md">strings</a>, even if they are a
  number.

<table>
  <thead>
  <tr>
    <th>Name</th>
    <th>Description</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td>Name</td>
    <td>The name of the set.</td>
  </tr>
  <tr>
    <td>Description</td>
    <td>The description of the set.</td>
  </tr>
  <tr>
    <td>ImageAssetId</td>
    <td>An assetId for the icon of the set.</td>
  </tr>
  <tr>
    <td>CreatorName</td>
    <td>The creator of the set.</td>
  </tr>
  <tr>
    <td>AssetSetId</td>
    <td>The set's unique ID on the website.</td>
  </tr>
  <tr>
    <td>CategoryId</td>
    <td>Identical to AssetSetId</td>
  </tr>
  <tr>
    <td>SetType</td>
    <td>The type of set that this set is.</td>
  </tr>
  </tbody>
</table>


**Parameters**

- userId (`User`): The ID of the user whose sets to retrieve.


**Returns**

- result (`Array`): An array of dictionaries containing information about the user's sets.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** [Sets have been removed](https://devforum.roblox.com/t/sunsetting-sets/189402)
from Roblox.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:Insert

Inserts [Instance](Instance.md) into [Workspace](Workspace.md).


This function is a legacy method used to insert an [Instance](Instance.md) into
[Workspace](Workspace.md).


**Code Samples:** ["InsertService-Insert1"]

**Parameters**

- instance (`Instance`): The [Instance](Instance.md) to insert into [Workspace](Workspace.md).


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function has been superseded by `Class.InsertService:LoadAsset()`
which should be used in all new work.


**Security:** None

**Thread Safety:** Unsafe

### InsertService:LoadAsset

Returns a [Model](Model.md) containing the asset.


The LoadAsset function fetches an asset given its ID and returns a
[Model](Model.md) containing the asset. For example, to load this public
[Doge](https://www.roblox.com/library/257489726/Doge) [Model](Model.md), which
has the asset ID **_257489726_**, you can use:

```lua
local InsertService = game:GetService("InsertService")
local Workspace = game:GetService("Workspace")

local assetId = 257489726
local model = InsertService:LoadAsset(assetId)
model.Parent = Workspace
```

Calls to this function may fail if a server providing a model is having
problems. As such, it's generally a good idea to wrap calls to this
function in `pcall` to catch these kinds of errors.

```lua
local InsertService = game:GetService("InsertService")
local Workspace = game:GetService("Workspace")

local assetId = 257489726

local success, model = pcall(InsertService.LoadAsset, InsertService, assetId)
if success and model then
	print("Model loaded successfully")
	model.Parent = Workspace
else
	print("Model failed to load!")
end
```

#### Security Check

An asset loaded by this function must meet one of the following:

- The asset must be **created or owned** by the game creator.
- The asset must be **shared** by the asset owner.
- The asset must be owned by Roblox.

Additionally, benign asset types such as t-shirts, shirts, pants and
avatar accessories are loadable from any game as they are `OpenUse`.

To load assets which do not meet the above criteria, such as free Models
published on the Store, you must use [AssetService:LoadAssetAsync()](AssetService.md)
and enable [AssetService.AllowInsertFreeAssets](AssetService.md).

See also:

- [AssetService:GetBundleDetailsAsync()](AssetService.md), to find out which assets
  are associated with a bundle.
- For plugins, see [DataModel:GetObjects()](DataModel.md)


**Code Samples:** ["InsertService-LoadAsset1"]

**Parameters**

- assetId (`int64`): The asset ID of the asset being loaded.


**Returns**

- result (`Instance`): An instance of the loaded asset.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["LoadOwnedAsset"]

### InsertService:loadAsset

**Parameters**

- assetId (`int64`): 

**Returns**

- result (`Instance`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This function is a deprecated variant of `Class.InsertService:LoadAsset()`
which should be used instead.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["LoadOwnedAsset"]

### InsertService:LoadAssetVersion

Returns a model inserted into [InsertService](InsertService.md) containing the asset
with the given assetVersionId.


Returns a model inserted into [InsertService](InsertService.md) containing the asset
with the given assetVersionId.


**Code Samples:** ["InsertService-LoadAssetVersion1"]

**Parameters**

- assetVersionId (`int64`): The version ID of the asset to load.


**Returns**

- result (`Instance`): A [Model](Model.md) containing the asset at the specified version.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["LoadOwnedAsset"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#insertservice) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
