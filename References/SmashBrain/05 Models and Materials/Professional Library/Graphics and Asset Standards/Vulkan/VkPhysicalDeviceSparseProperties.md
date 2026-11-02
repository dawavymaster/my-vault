---
title: "VkPhysicalDeviceSparseProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceSparseProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceSparseProperties - Structure specifying physical device sparse memory properties

## C Specification

The `VkPhysicalDeviceSparseProperties` structure is defined as:

```c
typedef struct VkPhysicalDeviceSparseProperties {
    VkBool32    residencyStandard2DBlockShape;
    VkBool32    residencyStandard2DMultisampleBlockShape;
    VkBool32    residencyStandard3DBlockShape;
    VkBool32    residencyAlignedMipSize;
    VkBool32    residencyNonResidentStrict;
} VkPhysicalDeviceSparseProperties;
```

## Members

  * `residencyStandard2DBlockShape`
    is `VK_TRUE` if the physical device will access all single-sample 2D
    sparse resources using the standard sparse image block shapes (based on
    image format), as described in the
    [Standard Sparse Image Block
    Shapes (Single Sample)](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-sparseblockshapessingle) table.
    If this property is not supported the value returned in the
    `imageGranularity` member of the `VkSparseImageFormatProperties`
    structure for single-sample 2D images is not required: to match the
    standard sparse image block dimensions listed in the table.
  * `residencyStandard2DMultisampleBlockShape`
    is `VK_TRUE` if the physical device will access all multisample 2D
    sparse resources using the standard sparse image block shapes (based on
    image format), as described in the
    [Standard Sparse Image Block Shapes
    (MSAA)](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-sparseblockshapesmsaa) table.
    If this property is not supported, the value returned in the
    `imageGranularity` member of the `VkSparseImageFormatProperties`
    structure for multisample 2D images is not required: to match the
    standard sparse image block dimensions listed in the table.
  * `residencyStandard3DBlockShape`
    is `VK_TRUE` if the physical device will access all 3D sparse
    resources using the standard sparse image block shapes (based on image
    format), as described in the
    [Standard Sparse Image Block
    Shapes (Single Sample)](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-sparseblockshapessingle) table.
    If this property is not supported, the value returned in the
    `imageGranularity` member of the `VkSparseImageFormatProperties`
    structure for 3D images is not required: to match the standard sparse
    image block dimensions listed in the table.
  * `residencyAlignedMipSize`
    is `VK_TRUE` if images with mip level dimensions that are not
    integer multiples of the corresponding dimensions of the sparse image
    block may be placed in the mip tail.
    If this property is not reported, only mip levels with dimensions
    smaller than the `imageGranularity` member of the
    `VkSparseImageFormatProperties` structure will be placed in the mip
    tail.
    If this property is reported the implementation is allowed to return
    `VK_SPARSE_IMAGE_FORMAT_ALIGNED_MIP_SIZE_BIT` in the `flags`
    member of `VkSparseImageFormatProperties`, indicating that mip level
    dimensions that are not integer multiples of the corresponding
    dimensions of the sparse image block will be placed in the mip tail.
  * `residencyNonResidentStrict`
    specifies whether the physical device can consistently access
    non-resident regions of a resource.
    If this property is `VK_TRUE`, access to non-resident regions of
    resources will be guaranteed to return values as if the resource was
    populated with 0; writes to non-resident regions will be discarded.

## Description

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceSparseProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md).
