---
title: "Blender API \u2014 Scene Objects and Data Management"
tags: [index, blender-api]
---

# Scene Objects and Data Management

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [AssetHandle](../Types/AssetHandle.md) | Reference to some asset | 1 | 0 |
| [AssetLibraryCollection](../Types/AssetLibraryCollection.md) | Collection of user asset libraries | 0 | 2 |
| [AssetMetaData](../Types/AssetMetaData.md) | Additional data stored for an asset data-block | 8 | 0 |
| [AssetRepresentation](../Types/AssetRepresentation.md) | Information about an entity that makes it possible for the asset system to deal with the entity as asset | 6 | 0 |
| [AssetShelf](../Types/AssetShelf.md) | Regions for quick access to assets | 9 | 4 |
| [AssetTag](../Types/AssetTag.md) | User defined tag (name token) | 1 | 0 |
| [AssetTags](../Types/AssetTags.md) | Collection of custom asset tags | 0 | 2 |
| [AssetWeakReference](../Types/AssetWeakReference.md) | Weak reference to some asset | 3 | 0 |
| [BlendData](../Types/BlendData.md) | Main data structure representing a .blend file and all its data-blocks | 44 | 0 |
| [BlendDataActions](../Types/BlendDataActions.md) | Collection of actions | 0 | 3 |
| [BlendDataArmatures](../Types/BlendDataArmatures.md) | Collection of armatures | 0 | 3 |
| [BlendDataBrushes](../Types/BlendDataBrushes.md) | Collection of brushes | 0 | 4 |
| [BlendDataCacheFiles](../Types/BlendDataCacheFiles.md) | Collection of cache files | 0 | 1 |
| [BlendDataCameras](../Types/BlendDataCameras.md) | Collection of cameras | 0 | 3 |
| [BlendDataCollections](../Types/BlendDataCollections.md) | Collection of collections | 0 | 3 |
| [BlendDataCurves](../Types/BlendDataCurves.md) | Collection of curves | 0 | 3 |
| [BlendDataFonts](../Types/BlendDataFonts.md) | Collection of fonts | 0 | 3 |
| [BlendDataGreasePencils](../Types/BlendDataGreasePencils.md) | Collection of annotations | 0 | 3 |
| [BlendDataGreasePencilsV3](../Types/BlendDataGreasePencilsV3.md) | Collection of Grease Pencils | 0 | 3 |
| [BlendDataHairCurves](../Types/BlendDataHairCurves.md) | Collection of hair curves | 0 | 3 |
| [BlendDataImages](../Types/BlendDataImages.md) | Collection of images | 0 | 4 |
| [BlendDataLattices](../Types/BlendDataLattices.md) | Collection of lattices | 0 | 3 |
| [BlendDataLibraries](../Types/BlendDataLibraries.md) | Collection of libraries | 0 | 2 |
| [BlendDataLights](../Types/BlendDataLights.md) | Collection of lights | 0 | 3 |
| [BlendDataLineStyles](../Types/BlendDataLineStyles.md) | Collection of line styles | 0 | 3 |
| [BlendDataMasks](../Types/BlendDataMasks.md) | Collection of masks | 0 | 3 |
| [BlendDataMaterials](../Types/BlendDataMaterials.md) | Collection of materials | 0 | 5 |
| [BlendDataMeshes](../Types/BlendDataMeshes.md) | Collection of meshes | 0 | 4 |
| [BlendDataMetaBalls](../Types/BlendDataMetaBalls.md) | Collection of metaballs | 0 | 3 |
| [BlendDataMovieClips](../Types/BlendDataMovieClips.md) | Collection of movie clips | 0 | 3 |
| [BlendDataObjects](../Types/BlendDataObjects.md) | Collection of objects | 0 | 3 |
| [BlendDataPaintCurves](../Types/BlendDataPaintCurves.md) | Collection of paint curves | 0 | 1 |
| [BlendDataPalettes](../Types/BlendDataPalettes.md) | Collection of palettes | 0 | 3 |
| [BlendDataParticles](../Types/BlendDataParticles.md) | Collection of particle settings | 0 | 3 |
| [BlendDataPointClouds](../Types/BlendDataPointClouds.md) | Collection of point clouds | 0 | 3 |
| [BlendDataProbes](../Types/BlendDataProbes.md) | Collection of light probes | 0 | 3 |
| [BlendDataScenes](../Types/BlendDataScenes.md) | Collection of scenes | 0 | 3 |
| [BlendDataScreens](../Types/BlendDataScreens.md) | Collection of screens | 0 | 1 |
| [BlendDataSounds](../Types/BlendDataSounds.md) | Collection of sounds | 0 | 3 |
| [BlendDataSpeakers](../Types/BlendDataSpeakers.md) | Collection of speakers | 0 | 3 |
| [BlendDataTexts](../Types/BlendDataTexts.md) | Collection of texts | 0 | 4 |
| [BlendDataTextures](../Types/BlendDataTextures.md) | Collection of textures | 0 | 3 |
| [BlendDataVolumes](../Types/BlendDataVolumes.md) | Collection of volumes | 0 | 3 |
| [BlendDataWindowManagers](../Types/BlendDataWindowManagers.md) | Collection of window managers | 0 | 1 |
| [BlendDataWorkSpaces](../Types/BlendDataWorkSpaces.md) | Collection of workspaces | 0 | 1 |
| [BlendDataWorlds](../Types/BlendDataWorlds.md) | Collection of worlds | 0 | 3 |
| [Collection](../Types/Collection.md) | Collection of Object data-blocks | 17 | 0 |
| [CollectionChild](../Types/CollectionChild.md) | Child collection with its collection related settings | 1 | 0 |
| [CollectionChildren](../Types/CollectionChildren.md) | Collection of child collections | 0 | 2 |
| [CollectionExport](../Types/CollectionExport.md) | No class description exposed; documented members are available. | 3 | 0 |
| [CollectionLightLinking](../Types/CollectionLightLinking.md) | Light linking settings of objects and children collections of a collection | 1 | 0 |
| [CollectionObject](../Types/CollectionObject.md) | Object of a collection with its collection related settings | 1 | 0 |
| [CollectionObjects](../Types/CollectionObjects.md) | Collection of collection objects | 0 | 2 |
| [CollectionProperty](../Types/CollectionProperty.md) | RNA collection property to define lists, arrays and mappings | 1 | 0 |
| [Depsgraph](../Types/Depsgraph.md) | No class description exposed; documented members are available. | 9 | 7 |
| [DepsgraphObjectInstance](../Types/DepsgraphObjectInstance.md) | Extended information about dependency graph object iterator (Warning: All data here is 'evaluated' one, not original .blend IDs) | 12 | 0 |
| [DepsgraphUpdate](../Types/DepsgraphUpdate.md) | Information about ID that was updated | 4 | 0 |
| [ID](../Types/ID.md) | Base type for data-blocks, defining a unique name, linking from other libraries and garbage collection | 20 | 16 |
| [IDMaterials](../Types/IDMaterials.md) | Collection of materials | 0 | 3 |
| [IDOverrideLibrary](../Types/IDOverrideLibrary.md) | Struct gathering all data needed by overridden linked IDs | 5 | 4 |
| [IDOverrideLibraryProperties](../Types/IDOverrideLibraryProperties.md) | Collection of override properties | 0 | 2 |
| [IDOverrideLibraryProperty](../Types/IDOverrideLibraryProperty.md) | Description of an overridden property | 2 | 0 |
| [IDOverrideLibraryPropertyOperation](../Types/IDOverrideLibraryPropertyOperation.md) | Description of an override operation over an overridden property | 8 | 0 |
| [IDOverrideLibraryPropertyOperations](../Types/IDOverrideLibraryPropertyOperations.md) | Collection of override operations | 0 | 2 |
| [IDViewerPathElem](../Types/IDViewerPathElem.md) | No class description exposed; documented members are available. | 1 | 0 |
| [Library](../Types/Library.md) | External .blend file from which data is linked | 5 | 1 |
| [LibraryWeakReference](../Types/LibraryWeakReference.md) | Read-only external reference to a linked data-block and its library file | 2 | 0 |
| [Object](../Types/Object.md) | Object data-block defining an object in a scene | 112 | 31 |
| [ObjectBase](../Types/ObjectBase.md) | An object instance in a View Layer (currently never exposed in Python API) | 3 | 0 |
| [ObjectConstraints](../Types/ObjectConstraints.md) | Collection of object constraints | 1 | 5 |
| [ObjectDisplay](../Types/ObjectDisplay.md) | Object display settings for 3D viewport | 1 | 0 |
| [ObjectLightLinking](../Types/ObjectLightLinking.md) | No class description exposed; documented members are available. | 2 | 0 |
| [ObjectLineArt](../Types/ObjectLineArt.md) | Object Line Art settings | 5 | 0 |
| [ObjectModifiers](../Types/ObjectModifiers.md) | Collection of object modifiers | 1 | 4 |
| [ObjectShaderFx](../Types/ObjectShaderFx.md) | Collection of object effects | 0 | 3 |
| [Scene](../Types/Scene.md) | Scene data-block, consisting in objects and defining time and render related settings | 58 | 8 |
| [SceneDisplay](../Types/SceneDisplay.md) | Scene display settings for 3D viewport | 9 | 0 |
| [SceneEEVEE](../Types/SceneEEVEE.md) | Scene display settings for 3D viewport | 55 | 0 |
| [SceneGpencil](../Types/SceneGpencil.md) | Render settings | 1 | 0 |
| [SceneHydra](../Types/SceneHydra.md) | Scene Hydra render engine settings | 1 | 0 |
| [SceneRenderView](../Types/SceneRenderView.md) | Render viewpoint for 3D stereo and multiview rendering | 4 | 0 |
| [SceneStrip](../Types/SceneStrip.md) | Sequence strip using the rendered image of a scene | 23 | 0 |
| [TransformOrientation](../Types/TransformOrientation.md) | No class description exposed; documented members are available. | 2 | 0 |
| [TransformOrientationSlot](../Types/TransformOrientationSlot.md) | No class description exposed; documented members are available. | 3 | 0 |
| [UnitSettings](../Types/UnitSettings.md) | No class description exposed; documented members are available. | 8 | 0 |
