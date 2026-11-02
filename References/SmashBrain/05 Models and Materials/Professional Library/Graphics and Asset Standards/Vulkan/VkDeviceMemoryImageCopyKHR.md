---
title: "VkDeviceMemoryImageCopyKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkDeviceMemoryImageCopyKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceMemoryImageCopyKHR - Structure specifying a copy operation between a memory range and texels in an image

## C Specification

The `VkDeviceMemoryImageCopyKHR` structure is defined as:

```c
typedef struct VkDeviceMemoryImageCopyKHR {
    VkStructureType             sType;
    const void*                 pNext;
    VkDeviceAddressRangeKHR     addressRange;
    VkAddressCommandFlagsKHR    addressFlags;
    uint32_t                    addressRowLength;
    uint32_t                    addressImageHeight;
    VkImageSubresourceLayers    imageSubresource;
    VkImageLayout               imageLayout;
    VkOffset3D                  imageOffset;
    VkExtent3D                  imageExtent;
} VkDeviceMemoryImageCopyKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `addressRange` is a `VkDeviceAddressRangeKHR` structure defining
    the address range accessed by the copy operation.
  * `addressFlags` is a tlink:VkAddressCommandFlagsKHR value defining
    the copy flags for the source address range.
  * `addressRowLength` specifies the total number of texels in the
    address range representing a row of texels in the x dimension.
    Each new row of pixels in the copy will be read at an offset increment
    by this number of texels.
  * `addressImageHeight` specifies the total number of rows of texels in
    the address range representing a 2D slice of texels in the x and y
    dimensions.
    Each new 2D slice of pixels in the copy will be read at an offset
    increment by this number of rows of texels.
  * `imageSubresource` is a `VkImageSubresourceLayers` used to
    specify the specific image subresources of the image used for the source
    or destination image data.
  * `imageLayout` is the [VkImageLayout](VkImageLayout.md) of the image subresource
    accessed by this copy.
  * `imageOffset` selects the initial `x`, `y`, `z` offsets
    in texels of the sub-region of the source or destination image data.
  * `imageExtent` is the size in texels of the image to copy in
    `width`, `height` and `depth`.

## Description

This structure defines a copy operation where `srcRange`.size bytes will
be copied from `srcRange`.address to `dstRange`.address.

### Valid Usage

  * 
    If the range specified by `addressRange` is not bound completely
    to memory when accessed, `addressFlags` must not include
    `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`
  * 
    If the buffer from which the range specified by `addressRange` was
    queried was created with `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `addressFlags` must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If the buffer from which the range specified by `addressRange` was
    queried was created without `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `addressFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    `addressFlags` must not include both
    `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created with
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `addressFlags` must
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created without
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `addressFlags` must not
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    `addressFlags` must not include both
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `addressFlags` must include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created without
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `addressFlags` must not include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    The `size` member of `addressRange` must be large enough to
    contain all address locations that are accessed by this copy according
    to [Buffer and Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-addressing)

  * 
    `addressRowLength` must be `0`, or greater than or equal to the
    `width` member of `imageExtent`
  * 
    `addressImageHeight` must be `0`, or greater than or equal to the
    `height` member of `imageExtent`
  * 
    The `aspectMask` member of `imageSubresource` must only have a
    single bit set
  * 
    `imageExtent`.width must not be 0
  * 
    `imageExtent`.height must not be 0
  * 
    `imageExtent`.depth must not be 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_MEMORY_IMAGE_COPY_KHR`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `addressFlags` is not `0`, `addressFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values
*  `imageSubresource` must be a valid `VkImageSubresourceLayers` structure
*  `imageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value

## See Also

reflink:VK_KHR_device_address_commands, tlink:VkAddressCommandFlagsKHR, [VkCopyDeviceMemoryImageInfoKHR](VkCopyDeviceMemoryImageInfoKHR.md), `VkDeviceAddressRangeKHR`, `VkExtent3D`, [VkImageLayout](VkImageLayout.md), `VkImageSubresourceLayers`, `VkOffset3D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceMemoryImageCopyKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkCopyDeviceMemoryImageInfoKHR](VkCopyDeviceMemoryImageInfoKHR.md), [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md).
