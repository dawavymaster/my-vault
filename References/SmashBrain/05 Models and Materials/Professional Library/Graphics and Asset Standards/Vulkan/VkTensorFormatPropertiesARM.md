---
title: "VkTensorFormatPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkTensorFormatPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorFormatPropertiesARM - Structure specifying properties of a format used to describe tensor elements

## C Specification

The `VkTensorFormatPropertiesARM` structure describes properties of a
[VkFormat](VkFormat.md) when that format is used to describe tensor elements.
These properties, like those of `VkFormatProperties2`, are independent
of any particular tensor.

The `VkTensorFormatPropertiesARM` structure is defined as:

```c
typedef struct VkTensorFormatPropertiesARM {
    VkStructureType          sType;
    void*                    pNext;
    VkFormatFeatureFlags2    optimalTilingTensorFeatures;
    VkFormatFeatureFlags2    linearTilingTensorFeatures;
} VkTensorFormatPropertiesARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `linearTilingTensorFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by tensors
    created with a `tiling` parameter of
    `VK_TENSOR_TILING_LINEAR_ARM`.
  * `optimalTilingTensorFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by tensors
    created with a `tiling` parameter of
    `VK_TENSOR_TILING_OPTIMAL_ARM`.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_FORMAT_PROPERTIES_ARM`

### Structure Chaining
Extends the structure::
  * `VkFormatProperties2`

## See Also

reflink:VK_ARM_tensors, tlink:VkFormatFeatureFlags2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorFormatPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md), [VkStructureType](VkStructureType.md).
