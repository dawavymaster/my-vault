---
title: "VkCopyCommandTransformInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyCommandTransformInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyCommandTransformInfoQCOM - Structure describing transform parameters of rotated copy command

## C Specification

The `VkCopyCommandTransformInfoQCOM` structure is defined as:

```c
typedef struct VkCopyCommandTransformInfoQCOM {
    VkStructureType                  sType;
    const void*                      pNext;
    VkSurfaceTransformFlagBitsKHR    transform;
} VkCopyCommandTransformInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `transform` is a [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
    describing the transform to be applied.

## Description

Including this structure in the `pNext` chain of
[VkBufferImageCopy2](VkBufferImageCopy2.md) defines a rotation to be performed when copying
between an image and a buffer.
Including this structure in the `pNext` chain of [VkBlitImageInfo2](VkBlitImageInfo2.md)
defines a rotation to be performed when blitting between two images.
If this structure is not specified in either case, the implementation
behaves as if it was specified with a `transform` equal to
`VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`.

Specifying a transform for a copy between an image and a buffer
[rotates the region accessed in
the image around the offset](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-rotation-addressing).
Specifying a transform for a blit performs a similar transform as described
in [Image Blits with Scaling and
Rotation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-images-scaling-rotation).

Rotations other than `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` can only
be specified for single-plane 2D images with a 1x1x1
[texel block extent](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes).

### Valid Usage
  * 
    `transform` must be `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`,
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, or
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_COMMAND_TRANSFORM_INFO_QCOM`

### Structure Chaining
Extends the structures::
  * [VkBufferImageCopy2](VkBufferImageCopy2.md)
  * [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md)
  * [VkImageBlit2](VkImageBlit2.md)

## See Also

reflink:VK_QCOM_rotated_copy_commands, [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyCommandTransformInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBlitImageInfo2](VkBlitImageInfo2.md), [VkBufferImageCopy2](VkBufferImageCopy2.md), [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md), [VkImageBlit2](VkImageBlit2.md), [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md).
