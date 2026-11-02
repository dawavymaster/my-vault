---
title: "VkMemoryRangeBarriersInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkMemoryRangeBarriersInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryRangeBarriersInfoKHR - Structure specifying memory range barriers

## C Specification

The `VkMemoryRangeBarriersInfoKHR` structure is defined as:

```c
typedef struct VkMemoryRangeBarriersInfoKHR {
    VkStructureType                   sType;
    const void*                       pNext;
    uint32_t                          memoryRangeBarrierCount;
    const VkMemoryRangeBarrierKHR*    pMemoryRangeBarriers;
} VkMemoryRangeBarriersInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `memoryRangeBarrierCount` is the length of the
    `pMemoryRangeBarriers` array.
  * `pMemoryRangeBarriers` is a pointer to an array of
    [VkMemoryRangeBarrierKHR](VkMemoryRangeBarrierKHR.md) structures defining memory dependencies
    between accesses to specified memory ranges.

## Description

When this structure is included in the `pNext` chain of
[VkDependencyInfo](VkDependencyInfo.md), it defines a set of
[memory dependencies](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-memory), as well as
[queue family ownership transfer
operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers), for a specified set of memory ranges.

If this structure is not included in the `pNext` chain of
[VkDependencyInfo](VkDependencyInfo.md), it is equivalent to specifying it with a
`memoryRangeBarrierCount` of 0.

Each member of `pMemoryRangeBarriers` defines a separate
[memory dependency](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-memory).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_RANGE_BARRIERS_INFO_KHR`
*  If `memoryRangeBarrierCount` is not `0`, `pMemoryRangeBarriers` must be a valid pointer to an array of `memoryRangeBarrierCount` valid [VkMemoryRangeBarrierKHR](VkMemoryRangeBarrierKHR.md) structures

### Structure Chaining
Extends the structure::
  * [VkDependencyInfo](VkDependencyInfo.md)

## See Also

reflink:VK_KHR_device_address_commands, [VkMemoryRangeBarrierKHR](VkMemoryRangeBarrierKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryRangeBarriersInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDependencyInfo](VkDependencyInfo.md), [VkMemoryRangeBarrierKHR](VkMemoryRangeBarrierKHR.md), [VkStructureType](VkStructureType.md).
