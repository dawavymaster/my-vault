---
title: "VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT - Structure describing ASTC 3D features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT` structure is
defined as:

```c
typedef struct VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           textureCompressionASTC_3D;
} VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT;
```

## Members

This structure describes the following feature:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `textureCompressionASTC_3D`
    indicates whether all of the ASTC 3D compressed texture formats are
    supported.
    If this feature is enabled, then the
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT`,
    `VK_FORMAT_FEATURE_BLIT_SRC_BIT` and
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT` features must
    be supported in `optimalTilingFeatures` for the following formats:
    * `VK_FORMAT_ASTC_3x3x3_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_3x3x3_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_3x3x3_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x3x3_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x3x3_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x3x3_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x4x3_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x4x3_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x4x3_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x4x4_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x4x4_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_4x4x4_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x4x4_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x4x4_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x4x4_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x5x4_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x5x4_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x5x4_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x5x5_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x5x5_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_5x5x5_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x5x5_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x5x5_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x5x5_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x6x5_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x6x5_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x6x5_SFLOAT_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x6x6_UNORM_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x6x6_SRGB_BLOCK_EXT`
    * `VK_FORMAT_ASTC_6x6x6_SFLOAT_BLOCK_EXT`

## Description

If the `VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TEXTURE_COMPRESSION_ASTC_3D_FEATURES_EXT`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_EXT_texture_compression_astc_3d, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceTextureCompressionASTC3DFeaturesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
