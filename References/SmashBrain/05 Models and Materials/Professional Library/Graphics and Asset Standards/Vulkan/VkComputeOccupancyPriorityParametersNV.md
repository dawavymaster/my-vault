---
title: "VkComputeOccupancyPriorityParametersNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc"
license: "CC-BY-4.0"
---

# VkComputeOccupancyPriorityParametersNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkComputeOccupancyPriorityParametersNV - Structure specifying compute occupancy priority parameters

## C Specification

The `VkComputeOccupancyPriorityParametersNV` structure is defined as:

```c
typedef struct VkComputeOccupancyPriorityParametersNV {
    VkStructureType    sType;
    const void*        pNext;
    float              occupancyPriority;
    float              occupancyThrottling;
} VkComputeOccupancyPriorityParametersNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `occupancyPriority` is a value specifying the occupancy priority for
    subsequent compute workloads, with a valid range of [0.0, 1.0].
    A value of 0.0 represents the lowest priority, while a value of 1.0 is
    the maximum priority.
    Default priority is specified by a value of 0.5.
  * `occupancyThrottling` is a value specifying the level of occupancy
    throttling applied to subsequent workloads, with a valid range of [0.0,
    1.0].
    A value of 0.0 (the default) means no throttling is applied, allowing
    workloads to use the full available compute capacity.
    Non-zero values represent increasing levels of throttling, with higher
    values resulting in more restrictive occupancy limits.
    A value of 1.0 represents the maximum level of throttling supported by
    the implementation.

## Description

### Valid Usage
  * 
    `occupancyPriority` must be between `0` and `1`, inclusive
  * 
    `occupancyThrottling` must be between `0` and `1`, inclusive

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMPUTE_OCCUPANCY_PRIORITY_PARAMETERS_NV`
*  `pNext` must be `NULL`

## See Also

reflink:VK_NV_compute_occupancy_priority, [VkStructureType](VkStructureType.md), [vkCmdSetComputeOccupancyPriorityNV](vkCmdSetComputeOccupancyPriorityNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkComputeOccupancyPriorityParametersNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkCmdSetComputeOccupancyPriorityNV](vkCmdSetComputeOccupancyPriorityNV.md).
