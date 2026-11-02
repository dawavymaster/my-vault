---
title: "VkDependencyInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkDependencyInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDependencyInfo - Structure specifying dependency information for a synchronization command

## C Specification

The `VkDependencyInfo` structure is defined as:

```c
typedef struct VkDependencyInfo {
    VkStructureType                  sType;
    const void*                      pNext;
    VkDependencyFlags                dependencyFlags;
    uint32_t                         memoryBarrierCount;
    const VkMemoryBarrier2*          pMemoryBarriers;
    uint32_t                         bufferMemoryBarrierCount;
    const VkBufferMemoryBarrier2*    pBufferMemoryBarriers;
    uint32_t                         imageMemoryBarrierCount;
    const VkImageMemoryBarrier2*     pImageMemoryBarriers;
} VkDependencyInfo;
```

```c
typedef VkDependencyInfo VkDependencyInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `dependencyFlags` is a bitmask of [VkDependencyFlagBits](VkDependencyFlagBits.md)
    specifying how execution and memory dependencies are formed.
  * `memoryBarrierCount` is the length of the `pMemoryBarriers`
    array.
  * `pMemoryBarriers` is a pointer to an array of [VkMemoryBarrier2](VkMemoryBarrier2.md)
    structures defining memory dependencies between any memory accesses.
  * `bufferMemoryBarrierCount` is the length of the
    `pBufferMemoryBarriers` array.
  * `pBufferMemoryBarriers` is a pointer to an array of
    [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md) structures defining memory dependencies
    between buffer ranges.
  * `imageMemoryBarrierCount` is the length of the
    `pImageMemoryBarriers` array.
  * `pImageMemoryBarriers` is a pointer to an array of
    [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md) structures defining memory dependencies
    between image subresources.

## Description

This structure defines a set of [memory dependencies](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-memory), as well as [queue
family ownership transfer operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) and
[image layout transitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).

Each member of `pMemoryBarriers`, `pBufferMemoryBarriers`, and
`pImageMemoryBarriers` defines a separate
[memory dependency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-memory).

### Valid Usage
  * 
    For each element of `pMemoryBarriers`, the `sType` value of each
    structure in the `pNext` chain must be unique
  * 
    For each element of `pMemoryBarriers`, `pNext` must be
either
    `NULL`
    or a pointer to a valid instance of [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md)
  * 
    If a `VkTensorDependencyInfoARM` structure is included in the
    `pNext` chain, a [VkTensorMemoryBarrierARM](VkTensorMemoryBarrierARM.md) structure must not
    be included in the `pNext` chain

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEPENDENCY_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkMemoryRangeBarriersInfoKHR](VkMemoryRangeBarriersInfoKHR.md), `VkTensorDependencyInfoARM`, or [VkTensorMemoryBarrierARM](VkTensorMemoryBarrierARM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `dependencyFlags` is not `0`, `dependencyFlags` must be a valid combination of [VkDependencyFlagBits](VkDependencyFlagBits.md) values
*  If `memoryBarrierCount` is not `0`, `pMemoryBarriers` must be a valid pointer to an array of `memoryBarrierCount` valid [VkMemoryBarrier2](VkMemoryBarrier2.md) structures
*  If `bufferMemoryBarrierCount` is not `0`, `pBufferMemoryBarriers` must be a valid pointer to an array of `bufferMemoryBarrierCount` valid [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md) structures
*  If `imageMemoryBarrierCount` is not `0`, `pImageMemoryBarriers` must be a valid pointer to an array of `imageMemoryBarrierCount` valid [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md) structures

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md), tlink:VkDependencyFlags, [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkMemoryBarrier2](VkMemoryBarrier2.md), [VkStructureType](VkStructureType.md), [vkCmdPipelineBarrier2](vkCmdPipelineBarrier2.md), [vkCmdPipelineBarrier2](vkCmdPipelineBarrier2.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDependencyInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md), [VkDependencyFlagBits](VkDependencyFlagBits.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkMemoryBarrier2](VkMemoryBarrier2.md), [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md), [VkMemoryRangeBarriersInfoKHR](VkMemoryRangeBarriersInfoKHR.md), [VkStructureType](VkStructureType.md), [VkTensorMemoryBarrierARM](VkTensorMemoryBarrierARM.md), [vkCmdPipelineBarrier2](vkCmdPipelineBarrier2.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md).
