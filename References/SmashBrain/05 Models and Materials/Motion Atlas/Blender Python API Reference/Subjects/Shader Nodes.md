---
title: "Blender API \u2014 Shader Nodes"
tags: [index, blender-api]
---

# Shader Nodes

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [ShaderNodeAddShader](../Types/ShaderNodeAddShader.md) | Add two Shaders together | 0 | 2 |
| [ShaderNodeAmbientOcclusion](../Types/ShaderNodeAmbientOcclusion.md) | Compute how much the hemisphere above the shading point is occluded, for example to add weathering effects to corners.<br>Note: For Cycles, this may slow down renders significantly | 3 | 2 |
| [ShaderNodeAttribute](../Types/ShaderNodeAttribute.md) | Retrieve attributes attached to objects or geometry | 2 | 2 |
| [ShaderNodeBackground](../Types/ShaderNodeBackground.md) | Add background light emission.<br>Note: This node should only be used for the world surface output | 0 | 2 |
| [ShaderNodeBevel](../Types/ShaderNodeBevel.md) | Generates normals with round corners.<br>Note: only supported in Cycles, and may slow down renders | 1 | 2 |
| [ShaderNodeBlackbody](../Types/ShaderNodeBlackbody.md) | Convert a blackbody temperature to an RGB value | 0 | 2 |
| [ShaderNodeBrightContrast](../Types/ShaderNodeBrightContrast.md) | Control the brightness and contrast of the input color | 0 | 2 |
| [ShaderNodeBsdfAnisotropic](../Types/ShaderNodeBsdfAnisotropic.md) | Reflection with microfacet distribution, used for materials such as metal or mirrors | 1 | 2 |
| [ShaderNodeBsdfDiffuse](../Types/ShaderNodeBsdfDiffuse.md) | Lambertian and Oren-Nayar diffuse reflection | 0 | 2 |
| [ShaderNodeBsdfGlass](../Types/ShaderNodeBsdfGlass.md) | Glass-like shader mixing refraction and reflection at grazing angles | 1 | 2 |
| [ShaderNodeBsdfHair](../Types/ShaderNodeBsdfHair.md) | Reflection and transmission shaders optimized for hair rendering | 1 | 2 |
| [ShaderNodeBsdfHairPrincipled](../Types/ShaderNodeBsdfHairPrincipled.md) | Physically-based, easy-to-use shader for rendering hair and fur | 2 | 2 |
| [ShaderNodeBsdfMetallic](../Types/ShaderNodeBsdfMetallic.md) | Metallic reflection with microfacet distribution, and metallic fresnel | 2 | 2 |
| [ShaderNodeBsdfPrincipled](../Types/ShaderNodeBsdfPrincipled.md) | Physically-based, easy-to-use shader for rendering surface materials, based on the OpenPBR model | 2 | 2 |
| [ShaderNodeBsdfRayPortal](../Types/ShaderNodeBsdfRayPortal.md) | Continue tracing from an arbitrary new position and in a new direction | 0 | 2 |
| [ShaderNodeBsdfRefraction](../Types/ShaderNodeBsdfRefraction.md) | Glossy refraction with sharp or microfacet distribution, typically used for materials that transmit light | 1 | 2 |
| [ShaderNodeBsdfSheen](../Types/ShaderNodeBsdfSheen.md) | Reflection for materials such as cloth.<br>Typically mixed with other shaders (such as a Diffuse Shader) and is not particularly useful on its own | 1 | 2 |
| [ShaderNodeBsdfToon](../Types/ShaderNodeBsdfToon.md) | Diffuse and Glossy shaders with cartoon light effects | 1 | 2 |
| [ShaderNodeBsdfTranslucent](../Types/ShaderNodeBsdfTranslucent.md) | Lambertian diffuse transmission | 0 | 2 |
| [ShaderNodeBsdfTransparent](../Types/ShaderNodeBsdfTransparent.md) | Transparency without refraction, passing straight through the surface as if there were no geometry | 0 | 2 |
| [ShaderNodeBump](../Types/ShaderNodeBump.md) | Generate a perturbed normal from a height texture for bump mapping. Typically used for faking highly detailed surfaces | 1 | 2 |
| [ShaderNodeCameraData](../Types/ShaderNodeCameraData.md) | Retrieve information about the camera and how it relates to the current shading point's position | 0 | 2 |
| [ShaderNodeClamp](../Types/ShaderNodeClamp.md) | Clamp a value between a minimum and a maximum | 1 | 2 |
| [ShaderNodeCombineColor](../Types/ShaderNodeCombineColor.md) | Create a color from individual components using multiple models | 1 | 2 |
| [ShaderNodeCombineHSV](../Types/ShaderNodeCombineHSV.md) | Deprecated | 0 | 2 |
| [ShaderNodeCombineRGB](../Types/ShaderNodeCombineRGB.md) | Deprecated | 0 | 2 |
| [ShaderNodeCombineXYZ](../Types/ShaderNodeCombineXYZ.md) | Create a vector from X, Y, and Z components | 0 | 2 |
| [ShaderNodeCustomGroup](../Types/ShaderNodeCustomGroup.md) | Custom Shader Group Node for Python nodes | 1 | 0 |
| [ShaderNodeDisplacement](../Types/ShaderNodeDisplacement.md) | Displace the surface along the surface normal | 1 | 2 |
| [ShaderNodeEeveeSpecular](../Types/ShaderNodeEeveeSpecular.md) | Similar to the Principled BSDF node but uses the specular workflow instead of metallic, which functions by specifying the facing (along normal) reflection color. Energy is not conserved, so the result may not be physically accurate | 0 | 2 |
| [ShaderNodeEmission](../Types/ShaderNodeEmission.md) | Lambertian emission shader | 0 | 2 |
| [ShaderNodeFloatCurve](../Types/ShaderNodeFloatCurve.md) | Map an input float to a curve and outputs a float value | 1 | 2 |
| [ShaderNodeFresnel](../Types/ShaderNodeFresnel.md) | Produce a blending factor depending on the angle between the surface normal and the view direction using Fresnel equations.<br>Typically used for mixing reflections at grazing angles | 0 | 2 |
| [ShaderNodeGamma](../Types/ShaderNodeGamma.md) | Apply a gamma correction | 0 | 2 |
| [ShaderNodeGroup](../Types/ShaderNodeGroup.md) | No class description exposed; documented members are available. | 1 | 2 |
| [ShaderNodeHairInfo](../Types/ShaderNodeHairInfo.md) | Retrieve hair curve information | 0 | 2 |
| [ShaderNodeHoldout](../Types/ShaderNodeHoldout.md) | Create a "hole" in the image with zero alpha transparency, which is useful for compositing.<br>Note: the holdout shader can only create alpha when transparency is enabled in the film settings | 0 | 2 |
| [ShaderNodeHueSaturation](../Types/ShaderNodeHueSaturation.md) | Apply a color transformation in the HSV color model | 0 | 2 |
| [ShaderNodeInvert](../Types/ShaderNodeInvert.md) | Invert a color, producing a negative | 0 | 2 |
| [ShaderNodeLayerWeight](../Types/ShaderNodeLayerWeight.md) | Produce a blending factor depending on the angle between the surface normal and the view direction.<br>Typically used for layering shaders with the Mix Shader node | 0 | 2 |
| [ShaderNodeLightFalloff](../Types/ShaderNodeLightFalloff.md) | Manipulate how light intensity decreases over distance. Typically used for non-physically-based effects; in reality light always falls off quadratically | 0 | 2 |
| [ShaderNodeLightPath](../Types/ShaderNodeLightPath.md) | Retrieve the type of incoming ray for which the shader is being executed.<br>Typically used for non-physically-based tricks | 0 | 2 |
| [ShaderNodeMapRange](../Types/ShaderNodeMapRange.md) | Remap a value from a range to a target range | 3 | 2 |
| [ShaderNodeMapping](../Types/ShaderNodeMapping.md) | Transform the input vector by applying translation, rotation, and scale | 1 | 2 |
| [ShaderNodeMath](../Types/ShaderNodeMath.md) | Perform math operations | 2 | 2 |
| [ShaderNodeMix](../Types/ShaderNodeMix.md) | Mix values by a factor | 5 | 2 |
| [ShaderNodeMixRGB](../Types/ShaderNodeMixRGB.md) | Mix two input colors | 3 | 2 |
| [ShaderNodeMixShader](../Types/ShaderNodeMixShader.md) | Mix two shaders together. Typically used for material layering | 0 | 2 |
| [ShaderNodeNewGeometry](../Types/ShaderNodeNewGeometry.md) | Retrieve geometric information about the current shading point | 0 | 2 |
| [ShaderNodeNormal](../Types/ShaderNodeNormal.md) | Generate a normal vector and a dot product | 0 | 2 |
| [ShaderNodeNormalMap](../Types/ShaderNodeNormalMap.md) | Generate a perturbed normal from an RGB normal map image. Typically used for faking highly detailed surfaces | 2 | 2 |
| [ShaderNodeObjectInfo](../Types/ShaderNodeObjectInfo.md) | Retrieve information about the object instance | 0 | 2 |
| [ShaderNodeOutputAOV](../Types/ShaderNodeOutputAOV.md) | Arbitrary Output Variables.<br>Provide custom render passes for arbitrary shader node outputs | 1 | 2 |
| [ShaderNodeOutputLight](../Types/ShaderNodeOutputLight.md) | Output light information to a light object | 2 | 2 |
| [ShaderNodeOutputLineStyle](../Types/ShaderNodeOutputLineStyle.md) | No class description exposed; documented members are available. | 5 | 2 |
| [ShaderNodeOutputMaterial](../Types/ShaderNodeOutputMaterial.md) | Output surface material information for use in rendering | 2 | 2 |
| [ShaderNodeOutputWorld](../Types/ShaderNodeOutputWorld.md) | Output light color information to the scene's World | 2 | 2 |
| [ShaderNodeParticleInfo](../Types/ShaderNodeParticleInfo.md) | Retrieve the data of the particle that spawned the object instance, for example to give variation to multiple instances of an object | 0 | 2 |
| [ShaderNodePointInfo](../Types/ShaderNodePointInfo.md) | Retrieve information about points in a point cloud | 0 | 2 |
| [ShaderNodeRGB](../Types/ShaderNodeRGB.md) | A color picker | 0 | 2 |
| [ShaderNodeRGBCurve](../Types/ShaderNodeRGBCurve.md) | Apply color corrections for each color channel | 1 | 2 |
| [ShaderNodeRGBToBW](../Types/ShaderNodeRGBToBW.md) | Convert a color's luminance to a grayscale value | 0 | 2 |
| [ShaderNodeScript](../Types/ShaderNodeScript.md) | Generate an OSL shader from a file or text data-block.<br>Note: OSL shaders are not supported on all GPU backends | 6 | 2 |
| [ShaderNodeSeparateColor](../Types/ShaderNodeSeparateColor.md) | Split a color into its individual components using multiple models | 1 | 2 |
| [ShaderNodeSeparateHSV](../Types/ShaderNodeSeparateHSV.md) | Deprecated | 0 | 2 |
| [ShaderNodeSeparateRGB](../Types/ShaderNodeSeparateRGB.md) | Deprecated | 0 | 2 |
| [ShaderNodeSeparateXYZ](../Types/ShaderNodeSeparateXYZ.md) | Split a vector into its X, Y, and Z components | 0 | 2 |
| [ShaderNodeShaderToRGB](../Types/ShaderNodeShaderToRGB.md) | Convert rendering effect (such as light and shadow) to color. Typically used for non-photorealistic rendering, to apply additional effects on the output of BSDFs.<br>Note: only supported in EEVEE | 0 | 2 |
| [ShaderNodeSqueeze](../Types/ShaderNodeSqueeze.md) | Deprecated | 0 | 2 |
| [ShaderNodeSubsurfaceScattering](../Types/ShaderNodeSubsurfaceScattering.md) | Subsurface multiple scattering shader to simulate light entering the surface and bouncing internally.<br>Typically used for materials such as skin, wax, marble or milk | 1 | 2 |
| [ShaderNodeTangent](../Types/ShaderNodeTangent.md) | Generate a tangent direction for the Anisotropic BSDF | 3 | 2 |
| [ShaderNodeTexBrick](../Types/ShaderNodeTexBrick.md) | Generate a procedural texture producing bricks | 6 | 2 |
| [ShaderNodeTexChecker](../Types/ShaderNodeTexChecker.md) | Generate a checkerboard texture | 2 | 2 |
| [ShaderNodeTexCoord](../Types/ShaderNodeTexCoord.md) | Retrieve multiple types of texture coordinates.<br>Typically used as inputs for texture nodes | 2 | 2 |
| [ShaderNodeTexEnvironment](../Types/ShaderNodeTexEnvironment.md) | Sample an image file as an environment texture. Typically used to light the scene with the background node | 6 | 2 |
| [ShaderNodeTexGabor](../Types/ShaderNodeTexGabor.md) | Generate Gabor noise | 3 | 2 |
| [ShaderNodeTexGradient](../Types/ShaderNodeTexGradient.md) | Generate interpolated color and intensity values based on the input vector | 3 | 2 |
| [ShaderNodeTexIES](../Types/ShaderNodeTexIES.md) | Match real world lights with IES files, which store the directional intensity distribution of light sources | 3 | 2 |
| [ShaderNodeTexImage](../Types/ShaderNodeTexImage.md) | Sample an image file as a texture | 8 | 2 |
| [ShaderNodeTexMagic](../Types/ShaderNodeTexMagic.md) | Generate a psychedelic color texture | 3 | 2 |
| [ShaderNodeTexNoise](../Types/ShaderNodeTexNoise.md) | Generate fractal Perlin noise | 5 | 2 |
| [ShaderNodeTexPointDensity](../Types/ShaderNodeTexPointDensity.md) | Generate a volumetric point for each particle or vertex of another object | 10 | 5 |
| [ShaderNodeTexSky](../Types/ShaderNodeTexSky.md) | Generate a procedural sky texture | 15 | 2 |
| [ShaderNodeTexVoronoi](../Types/ShaderNodeTexVoronoi.md) | Generate Worley noise based on the distance to random points. Typically used to generate textures such as stones, water, or biological cells | 6 | 2 |
| [ShaderNodeTexWave](../Types/ShaderNodeTexWave.md) | Generate procedural bands or rings with noise | 6 | 2 |
| [ShaderNodeTexWhiteNoise](../Types/ShaderNodeTexWhiteNoise.md) | Return a random value or color based on an input seed | 1 | 2 |
| [ShaderNodeTree](../Types/ShaderNodeTree.md) | Node tree consisting of linked nodes used for materials (and other shading data-blocks) | 0 | 1 |
| [ShaderNodeUVAlongStroke](../Types/ShaderNodeUVAlongStroke.md) | No class description exposed; documented members are available. | 1 | 2 |
| [ShaderNodeUVMap](../Types/ShaderNodeUVMap.md) | Retrieve a UV map from the geometry, or the default fallback if none is specified | 2 | 2 |
| [ShaderNodeValToRGB](../Types/ShaderNodeValToRGB.md) | Map values to colors with the use of a gradient | 1 | 2 |
| [ShaderNodeValue](../Types/ShaderNodeValue.md) | Input numerical values to other nodes in the tree | 0 | 2 |
| [ShaderNodeVectorCurve](../Types/ShaderNodeVectorCurve.md) | Map input vector components with curves | 1 | 2 |
| [ShaderNodeVectorDisplacement](../Types/ShaderNodeVectorDisplacement.md) | Displace the surface along an arbitrary direction | 1 | 2 |
| [ShaderNodeVectorMath](../Types/ShaderNodeVectorMath.md) | Perform vector math operation | 1 | 2 |
| [ShaderNodeVectorRotate](../Types/ShaderNodeVectorRotate.md) | Rotate a vector around a pivot point (center) | 2 | 2 |
| [ShaderNodeVectorTransform](../Types/ShaderNodeVectorTransform.md) | Convert a vector, point, or normal between world, camera, and object coordinate space | 3 | 2 |
| [ShaderNodeVertexColor](../Types/ShaderNodeVertexColor.md) | Retrieve a color attribute, or the default fallback if none is specified | 1 | 2 |
| [ShaderNodeVolumeAbsorption](../Types/ShaderNodeVolumeAbsorption.md) | Absorb light as it passes through the volume | 0 | 2 |
| [ShaderNodeVolumeInfo](../Types/ShaderNodeVolumeInfo.md) | Read volume data attributes from volume grids | 0 | 2 |
| [ShaderNodeVolumePrincipled](../Types/ShaderNodeVolumePrincipled.md) | Combine all volume shading components into a single easy to use node | 0 | 2 |
| [ShaderNodeVolumeScatter](../Types/ShaderNodeVolumeScatter.md) | Scatter light as it passes through the volume, often used to add fog to a scene | 1 | 2 |
| [ShaderNodeWavelength](../Types/ShaderNodeWavelength.md) | Convert a wavelength value to an RGB value | 0 | 2 |
| [ShaderNodeWireframe](../Types/ShaderNodeWireframe.md) | Retrieve the edges of an object as it appears to Cycles.<br>Note: as meshes are triangulated before being processed by Cycles, topology will always appear triangulated | 1 | 2 |
