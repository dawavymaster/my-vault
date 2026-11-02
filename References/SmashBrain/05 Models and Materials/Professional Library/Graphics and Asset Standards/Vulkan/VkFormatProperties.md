---
title: "VkFormatProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkFormatProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFormatProperties - Structure specifying image format properties

## C Specification

The `VkFormatProperties` structure is defined as:

```c
typedef struct VkFormatProperties {
    VkFormatFeatureFlags    linearTilingFeatures;
    VkFormatFeatureFlags    optimalTilingFeatures;
    VkFormatFeatureFlags    bufferFeatures;
} VkFormatProperties;
```

## Members

  * `linearTilingFeatures` is a bitmask of [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md)
    specifying features supported by images created with a `tiling`
    parameter of `VK_IMAGE_TILING_LINEAR`.
  * `optimalTilingFeatures` is a bitmask of
    [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md) specifying features supported by images
    created with a `tiling` parameter of `VK_IMAGE_TILING_OPTIMAL`.
  * `bufferFeatures` is a bitmask of [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md)
    specifying features supported by buffers.

## Description

**NOTE**
If no format feature flags are supported, the format itself is not
supported, and images of that format cannot be created.

If `format` is block-compressed,
[requires sampler {YCbCr}
conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion),
or is a depth/stencil format then `bufferFeatures` must not support any
features for the format.

If `format` is not a multi-plane format then `linearTilingFeatures`
and `optimalTilingFeatures` must not contain
`VK_FORMAT_FEATURE_DISJOINT_BIT`.

## See Also

reflink:VK_VERSION_1_0, tlink:VkFormatFeatureFlags, `VkFormatProperties2`, `vkGetPhysicalDeviceFormatProperties`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFormatProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md).
