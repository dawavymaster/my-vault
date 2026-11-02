---
title: "VkTensorExplicitTilingFormatPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkTensorExplicitTilingFormatPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorExplicitTilingFormatPropertiesARM - Structure specifying properties of a format used to describe tensor elements with ARM-specific explicit tiling

## C Specification

The `VkTensorExplicitTilingFormatPropertiesARM` structure describes
properties of a [VkFormat](VkFormat.md) when that format is used to describe tensor
elements.
These properties, like those of `VkFormatProperties2`, are independent
of any particular tensor.

The `VkTensorExplicitTilingFormatPropertiesARM` structure is defined as:

```c
typedef struct VkTensorExplicitTilingFormatPropertiesARM {
    VkStructureType          sType;
    void*                    pNext;
    VkFormatFeatureFlags2    brick16TilingTensorFeatures;
    VkFormatFeatureFlags2    brick8TilingTensorFeatures;
    VkFormatFeatureFlags2    brick4TilingTensorFeatures;
    VkFormatFeatureFlags2    blockUTilingTensorFeatures;
    VkFormatFeatureFlags2    blockU64kTilingTensorFeatures;
} VkTensorExplicitTilingFormatPropertiesARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `brick16TilingTensorFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by tensors
    created with a `tiling` parameter of
    `VK_TENSOR_TILING_BRICK_16_WIDE_ARM`.
  * `brick8TilingTensorFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by tensors
    created with a `tiling` parameter of
    `VK_TENSOR_TILING_BRICK_8_WIDE_ARM`.
  * `brick4TilingTensorFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by tensors
    created with a `tiling` parameter of
    `VK_TENSOR_TILING_BRICK_4_WIDE_ARM`.
  * `blockUTilingTensorFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by tensors
    created with a `tiling` parameter of
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_ARM`.
  * `blockU64kTilingTensorFeatures` is a bitmask of
    [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md) specifying features supported by tensors
    created with a `tiling` parameter of
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM`.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_EXPLICIT_TILING_FORMAT_PROPERTIES_ARM`

### Structure Chaining
Extends the structure::
  * `VkFormatProperties2`

## See Also

reflink:VK_ARM_tensor_controls, tlink:VkFormatFeatureFlags2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorExplicitTilingFormatPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md), [VkStructureType](VkStructureType.md).
