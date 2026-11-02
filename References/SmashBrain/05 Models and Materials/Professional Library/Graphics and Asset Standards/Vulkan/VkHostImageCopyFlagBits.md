---
title: "VkHostImageCopyFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkHostImageCopyFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkHostImageCopyFlagBits - Bitmask specifying additional copy parameters

## C Specification

Bits which can be set in [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md)::`flags`,
[VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md)::`flags`, and
[VkCopyImageToImageInfo](VkCopyImageToImageInfo.md)::`flags`, specifying additional copy
parameters are:

```c
typedef enum VkHostImageCopyFlagBits {
    VK_HOST_IMAGE_COPY_MEMCPY_BIT = 0x00000001,
  // VK_HOST_IMAGE_COPY_MEMCPY is a legacy alias
    VK_HOST_IMAGE_COPY_MEMCPY = VK_HOST_IMAGE_COPY_MEMCPY_BIT,
  // Provided by VK_EXT_host_image_copy
    VK_HOST_IMAGE_COPY_MEMCPY_BIT_EXT = VK_HOST_IMAGE_COPY_MEMCPY_BIT,
  // Provided by VK_EXT_host_image_copy
  // VK_HOST_IMAGE_COPY_MEMCPY_EXT is a legacy alias
    VK_HOST_IMAGE_COPY_MEMCPY_EXT = VK_HOST_IMAGE_COPY_MEMCPY_BIT,
} VkHostImageCopyFlagBits;
```

```c
typedef VkHostImageCopyFlagBits VkHostImageCopyFlagBitsEXT;

```

## Description

  * `VK_HOST_IMAGE_COPY_MEMCPY_BIT` specifies that no memory layout
    swizzling is to be applied during data copy.
    For copies between memory and images, this flag indicates that image
    data in host memory is swizzled in exactly the same way as the image
    data on the device.
    Using this flag indicates that the implementations may use a simple
    memory copy to transfer the data between the host memory and the device
    memory.
    The format of the swizzled data in host memory is platform dependent and
    is not defined in this specification.

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, tlink:VkHostImageCopyFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkHostImageCopyFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md), [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md).
