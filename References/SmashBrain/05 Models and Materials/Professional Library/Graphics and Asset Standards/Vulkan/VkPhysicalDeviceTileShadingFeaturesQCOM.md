---
title: "VkPhysicalDeviceTileShadingFeaturesQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceTileShadingFeaturesQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceTileShadingFeaturesQCOM - Structure describing tile shading features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceTileShadingFeaturesQCOM` structure is defined as:

```c
typedef struct VkPhysicalDeviceTileShadingFeaturesQCOM {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           tileShading;
    VkBool32           tileShadingFragmentStage;
    VkBool32           tileShadingColorAttachments;
    VkBool32           tileShadingDepthAttachments;
    VkBool32           tileShadingStencilAttachments;
    VkBool32           tileShadingInputAttachments;
    VkBool32           tileShadingSampledAttachments;
    VkBool32           tileShadingPerTileDraw;
    VkBool32           tileShadingPerTileDispatch;
    VkBool32           tileShadingDispatchTile;
    VkBool32           tileShadingApron;
    VkBool32           tileShadingAnisotropicApron;
    VkBool32           tileShadingAtomicOps;
    VkBool32           tileShadingImageProcessing;
} VkPhysicalDeviceTileShadingFeaturesQCOM;
```

## Members

This structure describes the following features:

  *  `tileShading` indicates that the
    implementation supports [tile shading render
    pass](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading) instances.
  *  `tileShadingFragmentStage`
    indicates that the implementation supports tile shading in the fragment
    stage.
  * 
    `tileShadingColorAttachments` indicates that the implementation
    supports access to color attachments in a tile shader.
  * 
    `tileShadingDepthAttachments` indicates that the implementation
    supports access to depth aspect of depth stencil attachments.
  * 
    `tileShadingStencilAttachments` indicates that the implementation
    supports access to stencil aspect of depth stencil attachments.
  * 
    `tileShadingInputAttachments` indicates that the implementation
    supports access to input attachments.
  * 
    `tileShadingSampledAttachments` indicates that the implementation
    supports access to sampling of tile attachments.
  *  `tileShadingPerTileDraw`
    indicates that the implementation supports the recording of vkCmdDraw*
    commands when [per-tile execution
    model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model) is enabled.
  *  `tileShadingPerTileDispatch`
    indicates that the implementation supports the recording of
    [vkCmdDispatch](vkCmdDispatch.md)* commands within those regions of a command buffer
    where the [per-tile execution
    model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model) is enabled.
  *  `tileShadingDispatchTile`
    indicates that the implementation supports the recording of
    [vkCmdDispatchTileQCOM](vkCmdDispatchTileQCOM.md) commands.
  *  `tileShadingApron` indicates that the
    implementation supports
    [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`apronSize` value other
    than (0,0).
    See [Tiling Aprons](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading-aprons) for more
    information.
  * 
    `tileShadingAnisotropicApron` indicates that the implementation
    supports [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md)::`apronSize`
    set to a value where `apronSize`.width differs from
    `apronSize`.height.
  *  `tileShadingAtomicOps` indicates
    that the implementation supports atomic operations on
    [tile attachment variables](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-tile-attachment).
  *  `tileShadingImageProcessing`
    indicates that the implementation supports [image
    processing operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-weightimage) with tile attachments.

## Description

If the `VkPhysicalDeviceTileShadingFeaturesQCOM` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceTileShadingFeaturesQCOM`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TILE_SHADING_FEATURES_QCOM`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_QCOM_tile_shading, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceTileShadingFeaturesQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkStructureType](VkStructureType.md), [vkCmdDispatch](vkCmdDispatch.md), [vkCmdDispatchTileQCOM](vkCmdDispatchTileQCOM.md), [vkCmdDraw](vkCmdDraw.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
