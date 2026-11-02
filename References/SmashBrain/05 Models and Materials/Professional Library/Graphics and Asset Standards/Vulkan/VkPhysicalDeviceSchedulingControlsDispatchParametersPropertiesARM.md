---
title: "VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM - Structure containing scheduling control dispatch parameters properties of a physical device

## C Specification

The `VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM`
structure is defined as:

```c
typedef struct VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           schedulingControlsMaxWarpsCount;
    uint32_t           schedulingControlsMaxQueuedBatchesCount;
    uint32_t           schedulingControlsMaxWorkGroupBatchSize;
} VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM;
```

## Members

  * `schedulingControlsMaxWarpsCount`
    specifies the maximum number of warps that a shader core can run
    concurrently.
  * `schedulingControlsMaxQueuedWorkgroupBatchesCount`
    specifies the maximum number of workgroup batches that a shader core
    can queue.
  * `schedulingControlsMaxWorkGroupBatchSize`
    specifies the maximum size of workgroup batches that can be requested
    using [VkDispatchParametersARM](VkDispatchParametersARM.md)::`workGroupBatchSize`.

## Description

If the `VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

If
`VkPhysicalDeviceSchedulingControlsPropertiesARM`::`schedulingControlsFlags`
does not contain
`VK_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_DISPATCH_PARAMETERS_ARM` then
`schedulingControlsMaxWarpsCount` and
`schedulingControlsMaxQueuedBatchesCount` are undefined:.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SCHEDULING_CONTROLS_DISPATCH_PARAMETERS_PROPERTIES_ARM`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_ARM_scheduling_controls, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDispatchParametersARM](VkDispatchParametersARM.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
