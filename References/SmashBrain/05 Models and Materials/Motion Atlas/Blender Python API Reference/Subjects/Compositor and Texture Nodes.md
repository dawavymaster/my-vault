---
title: "Blender API \u2014 Compositor and Texture Nodes"
tags: [index, blender-api]
---

# Compositor and Texture Nodes

[Archive index](../INDEX.md) · [All subject routes](INDEX.md)

Version 4.4.3. These links navigate extracted RNA documentation. This route does not certify the behavior of the listed APIs. Use the exact type page and its version/limitations before implementing.

| Type | Extracted class description | Own properties | Own functions |
|---|---|---|---|
| [CompositorNode](../Types/CompositorNode.md) | No class description exposed; documented members are available. | 0 | 1 |
| [CompositorNodeAlphaOver](../Types/CompositorNodeAlphaOver.md) | Overlay a foreground image onto a background image | 2 | 2 |
| [CompositorNodeAntiAliasing](../Types/CompositorNodeAntiAliasing.md) | Smooth away jagged edges | 3 | 2 |
| [CompositorNodeBilateralblur](../Types/CompositorNodeBilateralblur.md) | Adaptively blur image, while retaining sharp edges | 3 | 2 |
| [CompositorNodeBlur](../Types/CompositorNodeBlur.md) | Blur an image, using several blur modes | 12 | 2 |
| [CompositorNodeBokehBlur](../Types/CompositorNodeBokehBlur.md) | Generate a bokeh type blur similar to Defocus. Unlike defocus an in-focus region is defined in the compositor | 3 | 2 |
| [CompositorNodeBokehImage](../Types/CompositorNodeBokehImage.md) | Generate image with bokeh shape for use with the Bokeh Blur filter node | 5 | 2 |
| [CompositorNodeBoxMask](../Types/CompositorNodeBoxMask.md) | Create rectangular mask suitable for use as a simple matte | 6 | 2 |
| [CompositorNodeBrightContrast](../Types/CompositorNodeBrightContrast.md) | Adjust brightness and contrast | 1 | 2 |
| [CompositorNodeChannelMatte](../Types/CompositorNodeChannelMatte.md) | Create matte based on differences in color channels | 6 | 2 |
| [CompositorNodeChromaMatte](../Types/CompositorNodeChromaMatte.md) | Create matte based on chroma values | 5 | 2 |
| [CompositorNodeColorBalance](../Types/CompositorNodeColorBalance.md) | Adjust color and values | 14 | 2 |
| [CompositorNodeColorCorrection](../Types/CompositorNodeColorCorrection.md) | Adjust the color of an image, separately in several tonal ranges (highlights, midtones and shadows) | 25 | 2 |
| [CompositorNodeColorMatte](../Types/CompositorNodeColorMatte.md) | Create matte using a given color, for green or blue screen footage | 3 | 2 |
| [CompositorNodeColorSpill](../Types/CompositorNodeColorSpill.md) | Remove colors from a blue or green screen, by reducing one RGB channel compared to the others | 8 | 2 |
| [CompositorNodeCombHSVA](../Types/CompositorNodeCombHSVA.md) | Deprecated | 0 | 2 |
| [CompositorNodeCombRGBA](../Types/CompositorNodeCombRGBA.md) | Deprecated | 0 | 2 |
| [CompositorNodeCombYCCA](../Types/CompositorNodeCombYCCA.md) | Deprecated | 1 | 2 |
| [CompositorNodeCombYUVA](../Types/CompositorNodeCombYUVA.md) | Deprecated | 0 | 2 |
| [CompositorNodeCombineColor](../Types/CompositorNodeCombineColor.md) | Combine an image from its composite color channels | 2 | 2 |
| [CompositorNodeCombineXYZ](../Types/CompositorNodeCombineXYZ.md) | Combine a vector from its individual components | 0 | 2 |
| [CompositorNodeComposite](../Types/CompositorNodeComposite.md) | Final render output | 1 | 2 |
| [CompositorNodeConvertColorSpace](../Types/CompositorNodeConvertColorSpace.md) | Convert between color spaces | 2 | 2 |
| [CompositorNodeCornerPin](../Types/CompositorNodeCornerPin.md) | Plane warp transformation using explicit corner values | 0 | 2 |
| [CompositorNodeCrop](../Types/CompositorNodeCrop.md) | Crops image to a smaller region, either making the cropped area transparent or resizing the image | 10 | 2 |
| [CompositorNodeCryptomatte](../Types/CompositorNodeCryptomatte.md) | Deprecated. Use Cryptomatte Node instead | 3 | 2 |
| [CompositorNodeCryptomatteV2](../Types/CompositorNodeCryptomatteV2.md) | Generate matte for individual objects and materials using Cryptomatte render passes | 17 | 2 |
| [CompositorNodeCurveRGB](../Types/CompositorNodeCurveRGB.md) | Perform level adjustments on each color channel of an image | 1 | 2 |
| [CompositorNodeCurveVec](../Types/CompositorNodeCurveVec.md) | Map input vector components with curves | 1 | 2 |
| [CompositorNodeCustomGroup](../Types/CompositorNodeCustomGroup.md) | Custom Compositor Group Node for Python nodes | 1 | 0 |
| [CompositorNodeDBlur](../Types/CompositorNodeDBlur.md) | Blur an image along a direction | 7 | 2 |
| [CompositorNodeDefocus](../Types/CompositorNodeDefocus.md) | Apply depth of field in 2D, using a Z depth map or mask | 10 | 2 |
| [CompositorNodeDenoise](../Types/CompositorNodeDenoise.md) | Denoise renders from Cycles and other ray tracing renderers | 3 | 2 |
| [CompositorNodeDespeckle](../Types/CompositorNodeDespeckle.md) | Smooth areas of an image in which noise is noticeable, while leaving complex areas untouched | 2 | 2 |
| [CompositorNodeDiffMatte](../Types/CompositorNodeDiffMatte.md) | Produce a matte that isolates foreground content by comparing it with a reference background image | 2 | 2 |
| [CompositorNodeDilateErode](../Types/CompositorNodeDilateErode.md) | Expand and shrink masks | 4 | 2 |
| [CompositorNodeDisplace](../Types/CompositorNodeDisplace.md) | Displace pixel position using an offset vector | 0 | 2 |
| [CompositorNodeDistanceMatte](../Types/CompositorNodeDistanceMatte.md) | Create matte based on 3D distance between colors | 3 | 2 |
| [CompositorNodeDoubleEdgeMask](../Types/CompositorNodeDoubleEdgeMask.md) | Create a gradient between two masks | 2 | 2 |
| [CompositorNodeEllipseMask](../Types/CompositorNodeEllipseMask.md) | Create elliptical mask suitable for use as a simple matte or vignette mask | 6 | 2 |
| [CompositorNodeExposure](../Types/CompositorNodeExposure.md) | Adjust brightness using a camera exposure parameter | 0 | 2 |
| [CompositorNodeFilter](../Types/CompositorNodeFilter.md) | Apply common image enhancement filters | 1 | 2 |
| [CompositorNodeFlip](../Types/CompositorNodeFlip.md) | Flip an image along a defined axis | 1 | 2 |
| [CompositorNodeGamma](../Types/CompositorNodeGamma.md) | Apply gamma correction | 0 | 2 |
| [CompositorNodeGlare](../Types/CompositorNodeGlare.md) | Add lens flares, fog and glows around bright parts of the image | 11 | 2 |
| [CompositorNodeGroup](../Types/CompositorNodeGroup.md) | No class description exposed; documented members are available. | 1 | 2 |
| [CompositorNodeHueCorrect](../Types/CompositorNodeHueCorrect.md) | Adjust hue, saturation, and value with a curve | 1 | 2 |
| [CompositorNodeHueSat](../Types/CompositorNodeHueSat.md) | Apply a color transformation in the HSV color model | 0 | 2 |
| [CompositorNodeIDMask](../Types/CompositorNodeIDMask.md) | Create a matte from an object or material index pass | 2 | 2 |
| [CompositorNodeImage](../Types/CompositorNodeImage.md) | Input image or movie file | 11 | 2 |
| [CompositorNodeInpaint](../Types/CompositorNodeInpaint.md) | Extend borders of an image into transparent or masked regions | 1 | 2 |
| [CompositorNodeInvert](../Types/CompositorNodeInvert.md) | Invert colors, producing a negative | 2 | 2 |
| [CompositorNodeKeying](../Types/CompositorNodeKeying.md) | Perform both chroma keying (to remove the backdrop) and despill (to correct color cast from the backdrop) | 12 | 2 |
| [CompositorNodeKeyingScreen](../Types/CompositorNodeKeyingScreen.md) | Create plates for use as a color reference for keying nodes | 3 | 2 |
| [CompositorNodeKuwahara](../Types/CompositorNodeKuwahara.md) | Apply smoothing filter that preserves edges, for stylized and painterly effects | 5 | 2 |
| [CompositorNodeLensdist](../Types/CompositorNodeLensdist.md) | Simulate distortion and dispersion from camera lenses | 3 | 2 |
| [CompositorNodeLevels](../Types/CompositorNodeLevels.md) | Compute average and standard deviation of pixel values | 1 | 2 |
| [CompositorNodeLumaMatte](../Types/CompositorNodeLumaMatte.md) | Create a matte based on luminance (brightness) difference | 2 | 2 |
| [CompositorNodeMapRange](../Types/CompositorNodeMapRange.md) | Map an input value range into a destination range | 1 | 2 |
| [CompositorNodeMapUV](../Types/CompositorNodeMapUV.md) | Map a texture using UV coordinates, to apply a texture to objects in compositing | 2 | 2 |
| [CompositorNodeMapValue](../Types/CompositorNodeMapValue.md) | Scale, offset and clamp values | 6 | 2 |
| [CompositorNodeMask](../Types/CompositorNodeMask.md) | Input mask from a mask datablock, created in the image editor | 8 | 2 |
| [CompositorNodeMath](../Types/CompositorNodeMath.md) | Perform math operations | 2 | 2 |
| [CompositorNodeMixRGB](../Types/CompositorNodeMixRGB.md) | Blend two images together using various blending modes | 3 | 2 |
| [CompositorNodeMovieClip](../Types/CompositorNodeMovieClip.md) | Input image or movie from a movie clip datablock, typically used for motion tracking | 1 | 2 |
| [CompositorNodeMovieDistortion](../Types/CompositorNodeMovieDistortion.md) | Remove lens distortion from footage, using motion tracking camera lens settings | 2 | 2 |
| [CompositorNodeNormal](../Types/CompositorNodeNormal.md) | Generate a normal vector and a dot product | 0 | 2 |
| [CompositorNodeNormalize](../Types/CompositorNodeNormalize.md) | Map values to 0 to 1 range, based on the minimum and maximum pixel values | 0 | 2 |
| [CompositorNodeOutputFile](../Types/CompositorNodeOutputFile.md) | Write image file to disk | 6 | 2 |
| [CompositorNodeOutputFileFileSlots](../Types/CompositorNodeOutputFileFileSlots.md) | Collection of File Output node slots | 0 | 4 |
| [CompositorNodeOutputFileLayerSlots](../Types/CompositorNodeOutputFileLayerSlots.md) | Collection of File Output node slots | 0 | 4 |
| [CompositorNodePixelate](../Types/CompositorNodePixelate.md) | Reduce detail in an image by making individual pixels more prominent, for a blocky or mosaic-like appearance | 1 | 2 |
| [CompositorNodePlaneTrackDeform](../Types/CompositorNodePlaneTrackDeform.md) | Replace flat planes in footage by another image, detected by plane tracks from motion tracking | 6 | 2 |
| [CompositorNodePosterize](../Types/CompositorNodePosterize.md) | Reduce number of colors in an image, converting smooth gradients into sharp transitions | 0 | 2 |
| [CompositorNodePremulKey](../Types/CompositorNodePremulKey.md) | Convert to and from premultiplied (associated) alpha | 1 | 2 |
| [CompositorNodeRGB](../Types/CompositorNodeRGB.md) | A color picker | 0 | 2 |
| [CompositorNodeRGBToBW](../Types/CompositorNodeRGBToBW.md) | Convert RGB input into grayscale using luminance | 0 | 2 |
| [CompositorNodeRLayers](../Types/CompositorNodeRLayers.md) | Input render passes from a scene render | 2 | 2 |
| [CompositorNodeRotate](../Types/CompositorNodeRotate.md) | Rotate image by specified angle | 1 | 2 |
| [CompositorNodeScale](../Types/CompositorNodeScale.md) | Change the size of the image | 4 | 2 |
| [CompositorNodeSceneTime](../Types/CompositorNodeSceneTime.md) | Input the current scene time in seconds or frames | 0 | 2 |
| [CompositorNodeSepHSVA](../Types/CompositorNodeSepHSVA.md) | Deprecated | 0 | 2 |
| [CompositorNodeSepRGBA](../Types/CompositorNodeSepRGBA.md) | Deprecated | 0 | 2 |
| [CompositorNodeSepYCCA](../Types/CompositorNodeSepYCCA.md) | Deprecated | 1 | 2 |
| [CompositorNodeSepYUVA](../Types/CompositorNodeSepYUVA.md) | Deprecated | 0 | 2 |
| [CompositorNodeSeparateColor](../Types/CompositorNodeSeparateColor.md) | Split an image into its composite color channels | 2 | 2 |
| [CompositorNodeSeparateXYZ](../Types/CompositorNodeSeparateXYZ.md) | Split a vector into its individual components | 0 | 2 |
| [CompositorNodeSetAlpha](../Types/CompositorNodeSetAlpha.md) | Add an alpha channel to an image | 1 | 2 |
| [CompositorNodeSplit](../Types/CompositorNodeSplit.md) | Combine two images for side-by-side display. Typically used in combination with a Viewer node | 2 | 2 |
| [CompositorNodeStabilize](../Types/CompositorNodeStabilize.md) | Stabilize footage using 2D stabilization motion tracking settings | 3 | 2 |
| [CompositorNodeSunBeams](../Types/CompositorNodeSunBeams.md) | Create sun beams based on image brightness | 2 | 2 |
| [CompositorNodeSwitch](../Types/CompositorNodeSwitch.md) | Switch between two images using a checkbox | 1 | 2 |
| [CompositorNodeSwitchView](../Types/CompositorNodeSwitchView.md) | Combine the views (left and right) into a single stereo 3D output | 0 | 2 |
| [CompositorNodeTexture](../Types/CompositorNodeTexture.md) | Generate texture pattern from texture datablock | 2 | 2 |
| [CompositorNodeTime](../Types/CompositorNodeTime.md) | Generate a factor value (from 0.0 to 1.0) between scene start and end time, using a curve mapping | 3 | 2 |
| [CompositorNodeTonemap](../Types/CompositorNodeTonemap.md) | Map one set of colors to another in order to approximate the appearance of high dynamic range | 8 | 2 |
| [CompositorNodeTrackPos](../Types/CompositorNodeTrackPos.md) | Provide information about motion tracking points, such as x and y values | 5 | 2 |
| [CompositorNodeTransform](../Types/CompositorNodeTransform.md) | Scale, translate and rotate an image | 1 | 2 |
| [CompositorNodeTranslate](../Types/CompositorNodeTranslate.md) | Offset an image | 3 | 2 |
| [CompositorNodeTree](../Types/CompositorNodeTree.md) | Node tree consisting of linked nodes used for compositing | 1 | 0 |
| [CompositorNodeValToRGB](../Types/CompositorNodeValToRGB.md) | Map values to colors with the use of a gradient | 1 | 2 |
| [CompositorNodeValue](../Types/CompositorNodeValue.md) | Input numerical values to other nodes in the node graph | 0 | 2 |
| [CompositorNodeVecBlur](../Types/CompositorNodeVecBlur.md) | Uses the vector speed render pass to blur the image pixels in 2D | 5 | 2 |
| [CompositorNodeViewer](../Types/CompositorNodeViewer.md) | Visualize data from inside a node graph, in the image editor or as a backdrop | 2 | 2 |
| [CompositorNodeZcombine](../Types/CompositorNodeZcombine.md) | Combine two images using depth maps | 2 | 2 |
| [TextureNodeAt](../Types/TextureNodeAt.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeBricks](../Types/TextureNodeBricks.md) | No class description exposed; documented members are available. | 4 | 2 |
| [TextureNodeChecker](../Types/TextureNodeChecker.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeCombineColor](../Types/TextureNodeCombineColor.md) | No class description exposed; documented members are available. | 1 | 2 |
| [TextureNodeCompose](../Types/TextureNodeCompose.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeCoordinates](../Types/TextureNodeCoordinates.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeCurveRGB](../Types/TextureNodeCurveRGB.md) | No class description exposed; documented members are available. | 1 | 2 |
| [TextureNodeCurveTime](../Types/TextureNodeCurveTime.md) | No class description exposed; documented members are available. | 3 | 2 |
| [TextureNodeDecompose](../Types/TextureNodeDecompose.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeDistance](../Types/TextureNodeDistance.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeGroup](../Types/TextureNodeGroup.md) | No class description exposed; documented members are available. | 1 | 2 |
| [TextureNodeHueSaturation](../Types/TextureNodeHueSaturation.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeImage](../Types/TextureNodeImage.md) | No class description exposed; documented members are available. | 2 | 2 |
| [TextureNodeInvert](../Types/TextureNodeInvert.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeMath](../Types/TextureNodeMath.md) | No class description exposed; documented members are available. | 2 | 2 |
| [TextureNodeMixRGB](../Types/TextureNodeMixRGB.md) | No class description exposed; documented members are available. | 3 | 2 |
| [TextureNodeOutput](../Types/TextureNodeOutput.md) | No class description exposed; documented members are available. | 1 | 2 |
| [TextureNodeRGBToBW](../Types/TextureNodeRGBToBW.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeRotate](../Types/TextureNodeRotate.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeScale](../Types/TextureNodeScale.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeSeparateColor](../Types/TextureNodeSeparateColor.md) | No class description exposed; documented members are available. | 1 | 2 |
| [TextureNodeTexBlend](../Types/TextureNodeTexBlend.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexClouds](../Types/TextureNodeTexClouds.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexDistNoise](../Types/TextureNodeTexDistNoise.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexMagic](../Types/TextureNodeTexMagic.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexMarble](../Types/TextureNodeTexMarble.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexMusgrave](../Types/TextureNodeTexMusgrave.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexNoise](../Types/TextureNodeTexNoise.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexStucci](../Types/TextureNodeTexStucci.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexVoronoi](../Types/TextureNodeTexVoronoi.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexWood](../Types/TextureNodeTexWood.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeTexture](../Types/TextureNodeTexture.md) | No class description exposed; documented members are available. | 2 | 2 |
| [TextureNodeTranslate](../Types/TextureNodeTranslate.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeValToNor](../Types/TextureNodeValToNor.md) | No class description exposed; documented members are available. | 0 | 2 |
| [TextureNodeValToRGB](../Types/TextureNodeValToRGB.md) | No class description exposed; documented members are available. | 1 | 2 |
| [TextureNodeViewer](../Types/TextureNodeViewer.md) | No class description exposed; documented members are available. | 0 | 2 |
