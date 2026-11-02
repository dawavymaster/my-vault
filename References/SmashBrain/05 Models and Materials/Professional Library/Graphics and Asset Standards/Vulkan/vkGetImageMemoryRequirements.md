---
title: "vkGetImageMemoryRequirements"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetImageMemoryRequirements

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetImageMemoryRequirements - Returns the memory requirements for specified Vulkan object

## C Specification

To determine the memory requirements for an image resource which is not
created with the `VK_IMAGE_CREATE_DISJOINT_BIT` flag set, call:

```c
void vkGetImageMemoryRequirements(
    VkDevice                                    device,
    VkImage                                     image,
    VkMemoryRequirements*                       pMemoryRequirements);
```

## Parameters

  * `device` is the logical device that owns the image.
  * `image` is the image to query.
  * `pMemoryRequirements` is a pointer to a `VkMemoryRequirements`
    structure in which the memory requirements of the image object are
    returned.

## Description

### Valid Usage
  * 
    `image` must not have been created with the
    `VK_IMAGE_CREATE_DISJOINT_BIT` flag set
  * 
    If `image` was created with the
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    external memory handle type, then `image` must be bound to memory
  * 
    If `image` was created with the
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX` external
    memory handle type, then `image` must be bound to memory

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `image` must be a valid `VkImage` handle
*  `pMemoryRequirements` must be a valid pointer to a `VkMemoryRequirements` structure
*  `image` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkImage`, `VkMemoryRequirements`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetImageMemoryRequirements).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
