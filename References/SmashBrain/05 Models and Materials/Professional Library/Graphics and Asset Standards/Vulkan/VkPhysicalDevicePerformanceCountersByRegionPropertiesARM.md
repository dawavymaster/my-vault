---
title: "VkPhysicalDevicePerformanceCountersByRegionPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDevicePerformanceCountersByRegionPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDevicePerformanceCountersByRegionPropertiesARM - Structure describing per region performance counter properties for a physical device

## C Specification

The `VkPhysicalDevicePerformanceCountersByRegionPropertiesARM` structure
is defined as:

```c
typedef struct VkPhysicalDevicePerformanceCountersByRegionPropertiesARM {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxPerRegionPerformanceCounters;
    VkExtent2D         performanceCounterRegionSize;
    uint32_t           rowStrideAlignment;
    uint32_t           regionAlignment;
    VkBool32           identityTransformOrder;
} VkPhysicalDevicePerformanceCountersByRegionPropertiesARM;
```

## Members

The members of the
`VkPhysicalDevicePerformanceCountersByRegionPropertiesARM` structure
describe the following:

## Description

  * `maxPerRegionPerformanceCounters` is the maximum number of
    performance counters that can be captured per region.
  * `performanceCounterRegionSize` is the width and height of each
    region for which performance counters can be captured.
  * `rowStrideAlignment` indicates the minimum row alignment for by
    region counters.
  * `regionAlignment` indicates the alignment between each region's
    counter values.
  * `identityTransformOrder` is a boolean value indicating whether per
    region counters are output in framebuffer-space order.

If the `VkPhysicalDevicePerformanceCountersByRegionPropertiesARM` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PERFORMANCE_COUNTERS_BY_REGION_PROPERTIES_ARM`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_ARM_performance_counters_by_region, `VkBool32`, `VkExtent2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDevicePerformanceCountersByRegionPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
