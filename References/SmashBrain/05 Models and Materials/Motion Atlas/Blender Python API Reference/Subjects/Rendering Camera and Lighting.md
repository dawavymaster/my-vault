---
title: "Blender API \u2014 Rendering Camera and Lighting"
tags: [index, blender-api]
---

# Rendering Camera and Lighting

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [AOV](../Types/AOV.md) | No class description exposed; documented members are available. | 3 | 0 |
| [AOVs](../Types/AOVs.md) | Collection of AOVs | 0 | 2 |
| [BakeSettings](../Types/BakeSettings.md) | Bake data for a Scene data-block | 29 | 0 |
| [Camera](../Types/Camera.md) | Camera data-block for storing camera settings | 53 | 1 |
| [CameraBackgroundImage](../Types/CameraBackgroundImage.md) | Image and settings for display in the 3D View background | 18 | 0 |
| [CameraBackgroundImages](../Types/CameraBackgroundImages.md) | Collection of background images | 0 | 3 |
| [CameraDOFSettings](../Types/CameraDOFSettings.md) | Depth of Field settings | 8 | 0 |
| [CameraStereoData](../Types/CameraStereoData.md) | Stereoscopy settings for a Camera data-block | 8 | 0 |
| [CryptomatteEntry](../Types/CryptomatteEntry.md) | No class description exposed; documented members are available. | 2 | 0 |
| [FreestyleLineSet](../Types/FreestyleLineSet.md) | Line set for associating lines and style parameters | 35 | 0 |
| [FreestyleLineStyle](../Types/FreestyleLineStyle.md) | Freestyle line style, reusable by multiple line sets | 54 | 0 |
| [FreestyleModuleSettings](../Types/FreestyleModuleSettings.md) | Style module configuration for specifying a style module | 2 | 0 |
| [FreestyleModules](../Types/FreestyleModules.md) | A list of style modules (to be applied from top to bottom) | 0 | 2 |
| [FreestyleSettings](../Types/FreestyleSettings.md) | Freestyle settings for a ViewLayer data-block | 13 | 0 |
| [LayerCollection](../Types/LayerCollection.md) | Layer collection | 8 | 3 |
| [Light](../Types/Light.md) | Light data-block for lighting a scene | 13 | 0 |
| [LightProbe](../Types/LightProbe.md) | Light Probe data-block for lighting capture objects | 14 | 0 |
| [LightProbeSphere](../Types/LightProbeSphere.md) | Light probe that captures precise lighting from all directions at a single point in space | 7 | 0 |
| [LightProbeVolume](../Types/LightProbeVolume.md) | Light probe that captures low frequency lighting inside a volume | 20 | 0 |
| [Lightgroup](../Types/Lightgroup.md) | No class description exposed; documented members are available. | 1 | 0 |
| [Lightgroups](../Types/Lightgroups.md) | Collection of Lightgroups | 0 | 2 |
| [LineStyleAlphaModifier_AlongStroke](../Types/LineStyleAlphaModifier_AlongStroke.md) | Change alpha transparency along stroke | 8 | 0 |
| [LineStyleAlphaModifier_CreaseAngle](../Types/LineStyleAlphaModifier_CreaseAngle.md) | Alpha transparency based on the angle between two adjacent faces | 10 | 0 |
| [LineStyleAlphaModifier_Curvature_3D](../Types/LineStyleAlphaModifier_Curvature_3D.md) | Alpha transparency based on the radial curvature of 3D mesh surfaces | 10 | 0 |
| [LineStyleAlphaModifier_DistanceFromCamera](../Types/LineStyleAlphaModifier_DistanceFromCamera.md) | Change alpha transparency based on the distance from the camera | 10 | 0 |
| [LineStyleAlphaModifier_DistanceFromObject](../Types/LineStyleAlphaModifier_DistanceFromObject.md) | Change alpha transparency based on the distance from an object | 11 | 0 |
| [LineStyleAlphaModifier_Material](../Types/LineStyleAlphaModifier_Material.md) | Change alpha transparency based on a material attribute | 9 | 0 |
| [LineStyleAlphaModifier_Noise](../Types/LineStyleAlphaModifier_Noise.md) | Alpha transparency based on random noise | 11 | 0 |
| [LineStyleAlphaModifier_Tangent](../Types/LineStyleAlphaModifier_Tangent.md) | Alpha transparency based on the direction of the stroke | 8 | 0 |
| [LineStyleAlphaModifiers](../Types/LineStyleAlphaModifiers.md) | Alpha modifiers for changing line alphas | 0 | 2 |
| [LineStyleColorModifier_AlongStroke](../Types/LineStyleColorModifier_AlongStroke.md) | Change line color along stroke | 6 | 0 |
| [LineStyleColorModifier_CreaseAngle](../Types/LineStyleColorModifier_CreaseAngle.md) | Change line color based on the underlying crease angle | 8 | 0 |
| [LineStyleColorModifier_Curvature_3D](../Types/LineStyleColorModifier_Curvature_3D.md) | Change line color based on the radial curvature of 3D mesh surfaces | 8 | 0 |
| [LineStyleColorModifier_DistanceFromCamera](../Types/LineStyleColorModifier_DistanceFromCamera.md) | Change line color based on the distance from the camera | 8 | 0 |
| [LineStyleColorModifier_DistanceFromObject](../Types/LineStyleColorModifier_DistanceFromObject.md) | Change line color based on the distance from an object | 9 | 0 |
| [LineStyleColorModifier_Material](../Types/LineStyleColorModifier_Material.md) | Change line color based on a material attribute | 8 | 0 |
| [LineStyleColorModifier_Noise](../Types/LineStyleColorModifier_Noise.md) | Change line color based on random noise | 9 | 0 |
| [LineStyleColorModifier_Tangent](../Types/LineStyleColorModifier_Tangent.md) | Change line color based on the direction of a stroke | 6 | 0 |
| [LineStyleColorModifiers](../Types/LineStyleColorModifiers.md) | Color modifiers for changing line colors | 0 | 2 |
| [LineStyleGeometryModifier_2DOffset](../Types/LineStyleGeometryModifier_2DOffset.md) | Add two-dimensional offsets to stroke backbone geometry | 7 | 0 |
| [LineStyleGeometryModifier_2DTransform](../Types/LineStyleGeometryModifier_2DTransform.md) | Apply two-dimensional scaling and rotation to stroke backbone geometry | 10 | 0 |
| [LineStyleGeometryModifier_BackboneStretcher](../Types/LineStyleGeometryModifier_BackboneStretcher.md) | Stretch the beginning and the end of stroke backbone | 4 | 0 |
| [LineStyleGeometryModifier_BezierCurve](../Types/LineStyleGeometryModifier_BezierCurve.md) | Replace stroke backbone geometry by a Bézier curve approximation of the original backbone geometry | 4 | 0 |
| [LineStyleGeometryModifier_Blueprint](../Types/LineStyleGeometryModifier_Blueprint.md) | Produce a blueprint using circular, elliptic, and square contour strokes | 9 | 0 |
| [LineStyleGeometryModifier_GuidingLines](../Types/LineStyleGeometryModifier_GuidingLines.md) | Modify the stroke geometry so that it corresponds to its main direction line | 4 | 0 |
| [LineStyleGeometryModifier_PerlinNoise1D](../Types/LineStyleGeometryModifier_PerlinNoise1D.md) | Add one-dimensional Perlin noise to stroke backbone geometry | 8 | 0 |
| [LineStyleGeometryModifier_PerlinNoise2D](../Types/LineStyleGeometryModifier_PerlinNoise2D.md) | Add two-dimensional Perlin noise to stroke backbone geometry | 8 | 0 |
| [LineStyleGeometryModifier_Polygonalization](../Types/LineStyleGeometryModifier_Polygonalization.md) | Modify the stroke geometry so that it looks more 'polygonal' | 4 | 0 |
| [LineStyleGeometryModifier_Sampling](../Types/LineStyleGeometryModifier_Sampling.md) | Specify a new sampling value that determines the resolution of stroke polylines | 4 | 0 |
| [LineStyleGeometryModifier_Simplification](../Types/LineStyleGeometryModifier_Simplification.md) | Simplify the stroke set | 4 | 0 |
| [LineStyleGeometryModifier_SinusDisplacement](../Types/LineStyleGeometryModifier_SinusDisplacement.md) | Add sinus displacement to stroke backbone geometry | 6 | 0 |
| [LineStyleGeometryModifier_SpatialNoise](../Types/LineStyleGeometryModifier_SpatialNoise.md) | Add spatial noise to stroke backbone geometry | 8 | 0 |
| [LineStyleGeometryModifier_TipRemover](../Types/LineStyleGeometryModifier_TipRemover.md) | Remove a piece of stroke at the beginning and the end of stroke backbone | 4 | 0 |
| [LineStyleGeometryModifiers](../Types/LineStyleGeometryModifiers.md) | Geometry modifiers for changing line geometries | 0 | 2 |
| [LineStyleTextureSlot](../Types/LineStyleTextureSlot.md) | Texture slot for textures in a LineStyle data-block | 9 | 0 |
| [LineStyleTextureSlots](../Types/LineStyleTextureSlots.md) | Collection of texture slots | 0 | 3 |
| [LineStyleThicknessModifier_AlongStroke](../Types/LineStyleThicknessModifier_AlongStroke.md) | Change line thickness along stroke | 10 | 0 |
| [LineStyleThicknessModifier_Calligraphy](../Types/LineStyleThicknessModifier_Calligraphy.md) | Change line thickness so that stroke looks like made with a calligraphic pen | 8 | 0 |
| [LineStyleThicknessModifier_CreaseAngle](../Types/LineStyleThicknessModifier_CreaseAngle.md) | Line thickness based on the angle between two adjacent faces | 12 | 0 |
| [LineStyleThicknessModifier_Curvature_3D](../Types/LineStyleThicknessModifier_Curvature_3D.md) | Line thickness based on the radial curvature of 3D mesh surfaces | 12 | 0 |
| [LineStyleThicknessModifier_DistanceFromCamera](../Types/LineStyleThicknessModifier_DistanceFromCamera.md) | Change line thickness based on the distance from the camera | 12 | 0 |
| [LineStyleThicknessModifier_DistanceFromObject](../Types/LineStyleThicknessModifier_DistanceFromObject.md) | Change line thickness based on the distance from an object | 13 | 0 |
| [LineStyleThicknessModifier_Material](../Types/LineStyleThicknessModifier_Material.md) | Change line thickness based on a material attribute | 11 | 0 |
| [LineStyleThicknessModifier_Noise](../Types/LineStyleThicknessModifier_Noise.md) | Line thickness based on random noise | 9 | 0 |
| [LineStyleThicknessModifier_Tangent](../Types/LineStyleThicknessModifier_Tangent.md) | Thickness based on the direction of the stroke | 10 | 0 |
| [LineStyleThicknessModifiers](../Types/LineStyleThicknessModifiers.md) | Thickness modifiers for changing line thickness | 0 | 2 |
| [RenderEngine](../Types/RenderEngine.md) | Render engine | 22 | 37 |
| [RenderLayer](../Types/RenderLayer.md) | No class description exposed; documented members are available. | 33 | 1 |
| [RenderPass](../Types/RenderPass.md) | No class description exposed; documented members are available. | 6 | 0 |
| [RenderPasses](../Types/RenderPasses.md) | Collection of render passes | 0 | 2 |
| [RenderResult](../Types/RenderResult.md) | Result of rendering, including all layers and passes | 4 | 2 |
| [RenderSettings](../Types/RenderSettings.md) | Rendering settings for a Scene data-block | 105 | 1 |
| [RenderSlot](../Types/RenderSlot.md) | Parameters defining the render slot | 1 | 1 |
| [RenderSlots](../Types/RenderSlots.md) | Collection of render layers | 2 | 1 |
| [RenderView](../Types/RenderView.md) | No class description exposed; documented members are available. | 1 | 0 |
| [RenderViews](../Types/RenderViews.md) | Collection of render views | 2 | 2 |
| [ViewLayer](../Types/ViewLayer.md) | View layer | 57 | 2 |
| [ViewLayerEEVEE](../Types/ViewLayerEEVEE.md) | View Layer settings for EEVEE | 3 | 0 |
| [ViewLayers](../Types/ViewLayers.md) | Collection of render layers | 0 | 3 |
| [World](../Types/World.md) | World data-block describing the environment and ambient lighting of a scene | 18 | 0 |
| [WorldLighting](../Types/WorldLighting.md) | Lighting for a World data-block | 2 | 0 |
| [WorldMistSettings](../Types/WorldMistSettings.md) | Mist settings for a World data-block | 6 | 0 |
