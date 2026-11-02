---
title: "VkRenderPassPerformanceCountersByRegionBeginInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassPerformanceCountersByRegionBeginInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassPerformanceCountersByRegionBeginInfoARM - Structure specifying per region performance counters

## C Specification

The `VkRenderPassPerformanceCountersByRegionBeginInfoARM` structure is
defined as:

```c
typedef struct VkRenderPassPerformanceCountersByRegionBeginInfoARM {
    VkStructureType           sType;
    void*                     pNext;
    uint32_t                  counterAddressCount;
    const VkDeviceAddress*    pCounterAddresses;
    VkBool32                  serializeRegions;
    uint32_t                  counterIndexCount;
    uint32_t*                 pCounterIndices;
} VkRenderPassPerformanceCountersByRegionBeginInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `counterAddressCount` is the number of entries in the
    `pCounterAddresses` array.
  * `pCounterAddresses` is a pointer to an array of
    `VkDeviceAddress` where performance counter data will be written.
  * `serializeRegions` controls whether the implementation serializes
    the execution of each region.
  * `counterIndexCount` is the number of entries in the
    `pCounterIndices` array.
  * `pCounterIndices` is a pointer to an array of
    `VkPerformanceCounterARM`::`counterID` values, as enumerated by
    [vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM](vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM.md),
    to enable in this render pass instance.

## Description

Performance counters values are written to each element of
`pCounterAddresses` in an implementation-dependent manner.
These writes execute in the
`VK_PIPELINE_STAGE_2_COLOR_ATTACHMENT_OUTPUT_BIT` pipeline stage.

The index into this array is calculated as:

```c
uint32_t index = s * L + l;
```

where `s` is the physical subpass index, `L` is the maximum number
of
views or
layers in the current render pass instance, and `l` is the index of the
current
view or
layer.

When using a render pass object with multiple subpasses, an implementation
may merge one or more subpasses.
The physical subpass index represents the index into the set of subpasses
that remain after such merge operations are done.

**NOTE**
The ``VK_EXT_subpass_merge_feedback`` extension can be used to
determine which if any subpasses have been merged.
The physical subpass index is equal to the `postMergeIndex` value provided
in `VkRenderPassSubpassFeedbackInfoEXT`.

Within each element of `pCounterAddresses`, counter values are written
in framebuffer-space order if
[VkPhysicalDevicePerformanceCountersByRegionPropertiesARM](VkPhysicalDevicePerformanceCountersByRegionPropertiesARM.md)::`identityTransformOrder`
is `VK_TRUE`.

Each counter value is written as an unsigned 32-bit integer value.

If the render pass has a fragment density map, performance counter values
are only written for regions where the fragment area is unchanged.

### Valid Usage
  * 
    `counterAddressCount` must be equal to $S {times} L$, where S
    is the number of subpasses in the current render pass instance, and L is
    the number of layers in the current render pass instance
    or the index of the most significant bit of any view mask in the current
    render pass instance
  * 
    For each element of `pCounterAddresses` that is not `0`, if the
    buffer from which it was queried is non-sparse then it must be bound
    completely and contiguously to a single `VkDeviceMemory` object
  * 
    For each element of `pCounterAddresses`[i], all device addresses
    between `pCounterAddresses`[i] and `pCounterAddresses`[i] plus N -
    1, must be in the buffer device address range of the same buffer, where
    N is given by $N = \mathbin{align}\left(\left\lceil w/rsw
    \right\rceil \times \mathbin{align}\left(c \times sizeof(uint32\_t),
    ra\right), rsa\right) \times \left\lceil h/rsh \right\rceil$, where
    `w` is the value of
    [VkRenderingInfo](VkRenderingInfo.md)::`renderArea`.extent.width, `h` is the
    value of [VkRenderingInfo](VkRenderingInfo.md)::`renderArea`.extent.height,
    `rsw` is the value of
    [VkPhysicalDevicePerformanceCountersByRegionPropertiesARM](VkPhysicalDevicePerformanceCountersByRegionPropertiesARM.md)::`performanceCounterRegionSize`.width,
    `rsh` is the value of
    [VkPhysicalDevicePerformanceCountersByRegionPropertiesARM](VkPhysicalDevicePerformanceCountersByRegionPropertiesARM.md)::`performanceCounterRegionSize`.height,
    `c` is the value of `counterIndexCount`, `ra` is the value
    of
    [VkPhysicalDevicePerformanceCountersByRegionPropertiesARM](VkPhysicalDevicePerformanceCountersByRegionPropertiesARM.md)::`regionAlignment`,
    and `rsa` is the value of
    [VkPhysicalDevicePerformanceCountersByRegionPropertiesARM](VkPhysicalDevicePerformanceCountersByRegionPropertiesARM.md)::`rowStrideAlignment`
  * 
    `counterIndexCount` must be less than or equal to
    [VkPhysicalDevicePerformanceCountersByRegionPropertiesARM](VkPhysicalDevicePerformanceCountersByRegionPropertiesARM.md)::`maxPerRegionPerformanceCounters`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_PERFORMANCE_COUNTERS_BY_REGION_BEGIN_INFO_ARM`
*  `pCounterAddresses` must be a valid pointer to an array of `counterAddressCount` `VkDeviceAddress` values
*  `pCounterIndices` must be a valid pointer to an array of `counterIndexCount` `uint32_t` values
*  `counterAddressCount` must be greater than `0`
*  `counterIndexCount` must be greater than `0`

### Structure Chaining
Extends the structures::
  * [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_ARM_performance_counters_by_region, `VkBool32`, `VkDeviceAddress`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassPerformanceCountersByRegionBeginInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevicePerformanceCountersByRegionPropertiesARM](VkPhysicalDevicePerformanceCountersByRegionPropertiesARM.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md), [vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM](vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM.md).
