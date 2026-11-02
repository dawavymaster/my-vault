---
title: "VkOpaqueCaptureDataCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkOpaqueCaptureDataCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkOpaqueCaptureDataCreateInfoEXT - Structure specifying opaque capture data

## C Specification

The `VkOpaqueCaptureDataCreateInfoEXT` structure is defined as:

```c
typedef struct VkOpaqueCaptureDataCreateInfoEXT {
    VkStructureType                      sType;
    const void*                          pNext;
    const VkHostAddressRangeConstEXT*    pData;
} VkOpaqueCaptureDataCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pData` is a pointer to the range of host memory containing opaque
    data previously captured via [vkGetImageOpaqueCaptureDataEXT](vkGetImageOpaqueCaptureDataEXT.md).

## Description

When an image is created with
`VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT` set in
[VkImageCreateInfo](VkImageCreateInfo.md)::`flags`, if the `pNext` chain of
[VkImageCreateInfo](VkImageCreateInfo.md) includes this structure, and `pData` is not
`NULL`, the implementation will attempt to recreate the image such that
descriptors written with [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md) will be
reproduced with the same bit pattern as during capture if possible.
If the implementation is unable to recreate the image based on this data,
image creation will fail and return
`VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS`.

When a tensor is created with
`VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM` set in
[VkTensorCreateInfoARM](VkTensorCreateInfoARM.md)::`flags`, if the `pNext` chain of
[VkTensorCreateInfoARM](VkTensorCreateInfoARM.md) includes this structure, and `pData` is not
`NULL`, the implementation will attempt to recreate the tensor such that
descriptors written with [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md) will be
reproduced with the same bit pattern as during capture if possible.
If the implementation is unable to recreate the tensor based on this data,
tensor creation will fail and return
`VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS`.

If this structure is not present, it is equivalent to setting `pData` to
`NULL`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_OPAQUE_CAPTURE_DATA_CREATE_INFO_EXT`
*  If `pData` is not `NULL`, `pData` must be a valid pointer to a valid `VkHostAddressRangeConstEXT` structure

### Structure Chaining
Extends the structures::
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md)

## See Also

reflink:VK_EXT_descriptor_heap, `VkHostAddressRangeConstEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkOpaqueCaptureDataCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [vkGetImageOpaqueCaptureDataEXT](vkGetImageOpaqueCaptureDataEXT.md), [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md).
