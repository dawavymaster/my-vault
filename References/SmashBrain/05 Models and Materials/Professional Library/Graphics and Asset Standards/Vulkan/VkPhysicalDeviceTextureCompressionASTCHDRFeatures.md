---
title: "VkPhysicalDeviceTextureCompressionASTCHDRFeatures"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceTextureCompressionASTCHDRFeatures

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceTextureCompressionASTCHDRFeatures - Structure describing ASTC HDR features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceTextureCompressionASTCHDRFeatures` structure is
defined as:

```c
typedef struct VkPhysicalDeviceTextureCompressionASTCHDRFeatures {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           textureCompressionASTC_HDR;
} VkPhysicalDeviceTextureCompressionASTCHDRFeatures;
```

```c
typedef VkPhysicalDeviceTextureCompressionASTCHDRFeatures VkPhysicalDeviceTextureCompressionASTCHDRFeaturesEXT;

```

## Members

This structure describes the following feature:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}features-textureCompressionASTC_HDR]]
    `textureCompressionASTC_HDR` indicates whether all of the ASTC HDR
    compressed texture formats are supported.
    If this feature is enabled, then the
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT`,
    `VK_FORMAT_FEATURE_BLIT_SRC_BIT` and
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT` features must
    be supported in `optimalTilingFeatures` for the following formats:
    * `VK_FORMAT_ASTC_4x4_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_5x4_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_5x5_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_6x5_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_6x6_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_8x5_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_8x6_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_8x8_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_10x5_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_10x6_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_10x8_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_10x10_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_12x10_SFLOAT_BLOCK`
    * `VK_FORMAT_ASTC_12x12_SFLOAT_BLOCK`
To query for additional properties, or if the feature is not enabled,
`vkGetPhysicalDeviceFormatProperties` and
[vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md) can be used to check for
supported properties of individual formats as normal.

If the `VkPhysicalDeviceTextureCompressionASTCHDRFeatures` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceTextureCompressionASTCHDRFeatures`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TEXTURE_COMPRESSION_ASTC_HDR_FEATURES`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_EXT_texture_compression_astc_hdr, reflink:VK_VERSION_1_3, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceTextureCompressionASTCHDRFeatures).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md).
