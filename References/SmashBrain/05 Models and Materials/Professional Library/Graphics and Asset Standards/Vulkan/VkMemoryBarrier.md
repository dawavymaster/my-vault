---
title: "VkMemoryBarrier"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkMemoryBarrier

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryBarrier - Structure specifying a global memory barrier

## C Specification

The `VkMemoryBarrier` structure is defined as:

WARNING: This functionality is superseded by VkMemoryBarrier2. See Legacy Functionality for more information.

```c
typedef struct VkMemoryBarrier {
    VkStructureType    sType;
    const void*        pNext;
    VkAccessFlags      srcAccessMask;
    VkAccessFlags      dstAccessMask;
} VkMemoryBarrier;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [source access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).
  * `dstAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [destination access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).

## Description

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to access types in the [source access
mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks) specified by
`srcAccessMask` and, if a [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md) is passed
in `pNext`, `srcAccessMask3`.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to access types in the [destination
access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks) specified by
`dstAccessMask` and, if a [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md) is passed
in `pNext`, `dstAccessMask3`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_BARRIER`
*  `pNext` must be `NULL`
*  If `srcAccessMask` is not `0`, `srcAccessMask` must be a valid combination of `VkAccessFlagBits` values
*  If `dstAccessMask` is not `0`, `dstAccessMask` must be a valid combination of `VkAccessFlagBits` values

## See Also

reflink:VK_VERSION_1_0, tlink:VkAccessFlags, [VkStructureType](VkStructureType.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md), [vkCmdWaitEvents](vkCmdWaitEvents.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryBarrier).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryBarrier2](VkMemoryBarrier2.md), [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md), [VkStructureType](VkStructureType.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md), [vkCmdWaitEvents](vkCmdWaitEvents.md).
