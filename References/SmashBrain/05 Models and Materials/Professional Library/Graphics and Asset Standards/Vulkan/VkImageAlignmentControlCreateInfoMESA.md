---
title: "VkImageAlignmentControlCreateInfoMESA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageAlignmentControlCreateInfoMESA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageAlignmentControlCreateInfoMESA - Specify image alignment

## C Specification

If the `pNext` list of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageAlignmentControlCreateInfoMESA` structure, then that structure
describes desired alignment for this image.

The `VkImageAlignmentControlCreateInfoMESA` structure is defined as:

```c
typedef struct VkImageAlignmentControlCreateInfoMESA {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           maximumRequestedAlignment;
} VkImageAlignmentControlCreateInfoMESA;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `maximumRequestedAlignment` specifies the maximum alignment for the
    image.

## Description

If `maximumRequestedAlignment` is not 0, the implementation should
choose an image memory layout that requires an alignment no larger than
`maximumRequestedAlignment` as reported in
`VkMemoryRequirements`::`alignment`.
If such a layout does not exist for the given image creation parameters, the
implementation should return the smallest alignment which is supported in
`VkMemoryRequirements`.

If an implementation needs to disable image compression for
`maximumRequestedAlignment` to be honored - where a larger alignment
would enable image compression - the implementation should not use
`maximumRequestedAlignment`, and should return the smallest alignment
which does not compromise compression.
If the [`imageCompressionControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageCompressionControl)
feature is enabled, the application can chain a
[VkImageCompressionControlEXT](VkImageCompressionControlEXT.md) with
`VK_IMAGE_COMPRESSION_DISABLED_EXT`.
In this case, image compression considerations should not apply when the
implementation decides alignment.

### Valid Usage
  * 
    If `maximumRequestedAlignment` is not 0,
    `maximumRequestedAlignment` must be a power of two
  * 
    If `maximumRequestedAlignment` is not 0, the bitwise-and of
    `maximumRequestedAlignment` and
    [`supportedImageAlignmentMask`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-supportedImageAlignmentMask)
    must be non-zero
  * 
    [`imageAlignmentControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageAlignmentControl) must be
    enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_ALIGNMENT_CONTROL_CREATE_INFO_MESA`

### Structure Chaining
Extends the structure::
  * [VkImageCreateInfo](VkImageCreateInfo.md)

## See Also

reflink:VK_MESA_image_alignment_control, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageAlignmentControlCreateInfoMESA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md).
