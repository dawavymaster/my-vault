---
title: "VkFormatProperties3"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkFormatProperties3

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkFormatProperties3 - Structure specifying image format properties

## C Specification

To query supported format extended features which are properties of the
physical device, add `VkFormatProperties3` structure to the `pNext`
chain of `VkFormatProperties2`.

The `VkFormatProperties3` structure is defined as:

```c
typedef struct VkFormatProperties3 {
    VkStructureType          sType;
    void*                    pNext;
    VkFormatFeatureFlags2    linearTilingFeatures;
    VkFormatFeatureFlags2    optimalTilingFeatures;
    VkFormatFeatureFlags2    bufferFeatures;
} VkFormatProperties3;
```

```c
typedef VkFormatProperties3 VkFormatProperties3KHR;

```

## Members

  * `linearTilingFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by images
    created with a `tiling` parameter of `VK_IMAGE_TILING_LINEAR`.
  * `optimalTilingFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by images
    created with a `tiling` parameter of `VK_IMAGE_TILING_OPTIMAL`.
  * `bufferFeatures` is a bitmask of [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md)
    specifying features supported by buffers.

## Description

The bits reported in `linearTilingFeatures`, `optimalTilingFeatures`
and `bufferFeatures` must include the bits reported in the
corresponding fields of `VkFormatProperties2`::`formatProperties`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_FORMAT_PROPERTIES_3`

### Structure Chaining
Extends the structure::
  * `VkFormatProperties2`

## See Also

reflink:VK_KHR_format_feature_flags2, reflink:VK_VERSION_1_3, tlink:VkFormatFeatureFlags2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFormatProperties3).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md), [VkStructureType](VkStructureType.md).
