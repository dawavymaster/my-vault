---
title: "VkPhysicalDeviceMemoryBudgetPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMemoryBudgetPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceMemoryBudgetPropertiesEXT - Structure specifying physical device memory budget and usage

## C Specification

If the `VkPhysicalDeviceMemoryBudgetPropertiesEXT` structure is included
in the `pNext` chain of `VkPhysicalDeviceMemoryProperties2`, it is
filled with the current memory budgets and usages.

The `VkPhysicalDeviceMemoryBudgetPropertiesEXT` structure is defined as:

```c
typedef struct VkPhysicalDeviceMemoryBudgetPropertiesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkDeviceSize       heapBudget[VK_MAX_MEMORY_HEAPS];
    VkDeviceSize       heapUsage[VK_MAX_MEMORY_HEAPS];
} VkPhysicalDeviceMemoryBudgetPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `heapBudget` is an array of `VK_MAX_MEMORY_HEAPS`
    `VkDeviceSize` values in which memory budgets are returned, with
    one element for each memory heap.
    A heap's budget provides a guideline for how much total memory the
    current process can use at any given time before allocations may start
    failing or causing performance degradation.
    The values may change based on other activity in the system that is
    outside the scope and control of the Vulkan implementation.
  * `heapUsage` is an array of `VK_MAX_MEMORY_HEAPS`
    `VkDeviceSize` values in which memory usages are returned, with
    one element for each memory heap.
    A heap's usage is an estimate of how much memory the current process has
    allocated from that heap.

## Description

The values returned in this structure are not invariant.
The `heapBudget` and `heapUsage` values must be zero for array
elements greater than or equal to
[VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md)::`memoryHeapCount`.
The `heapBudget` value must be non-zero for array elements less than
[VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md)::`memoryHeapCount`.
The `heapBudget` value must be less than or equal to
`VkMemoryHeap`::`size` for each heap.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MEMORY_BUDGET_PROPERTIES_EXT`

### Structure Chaining
Extends the structure::
  * `VkPhysicalDeviceMemoryProperties2`

## See Also

reflink:VK_EXT_memory_budget, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMemoryBudgetPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md), [VkStructureType](VkStructureType.md).
