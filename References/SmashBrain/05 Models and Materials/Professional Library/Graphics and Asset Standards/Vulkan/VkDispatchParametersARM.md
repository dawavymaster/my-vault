---
title: "VkDispatchParametersARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc"
license: "CC-BY-4.0"
---

# VkDispatchParametersARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDispatchParametersARM - Structure specifying parameters that affect dispatch commands

## C Specification

The `VkDispatchParametersARM` structure is defined as:

```c
typedef struct VkDispatchParametersARM {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           workGroupBatchSize;
    uint32_t           maxQueuedWorkGroupBatches;
    uint32_t           maxWarpsPerShaderCore;
} VkDispatchParametersARM;
```

## Members

  * `workGroupBatchSize`, if it is not 0, is the number of workgroups in
    each batch distributed to shader cores.
    Otherwise, the implementation selects the number of workgroups in each
    batch.
  * `maxQueuedWorkGroupBatches`, if it is not 0, is the maximum number
    of workgroup batches that shader cores may queue.
    Otherwise, the implementation selects the maximum number of workgroup
    batches that shader cores may queue.
  * `maxWarpsPerShaderCore`, if it is not 0, is the maximum number of
    warps that may run concurrently on individual shader cores.
    Otherwise, the implementation selects the maximum number of warps that
    may run concurrently on individual shader cores.

## Description

### Valid Usage
  * 
    `maxWarpsPerShaderCore` must be less than or equal to
    [VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM](VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM.md)::`schedulingControlsMaxWarpCount`
  * 
    `maxQueuedWorkGroupBatches` must be less than or equal to
    [VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM](VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM.md)::`schedulingControlsMaxQueuedBatchesCount`
  * 
    `workGroupBatchSize` must be less than or equal to
    `VkPhysicalDeviceSchedulingControlsPropertiesARM`::`schedulingControlsMaxWorkGroupBatchSize`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DISPATCH_PARAMETERS_ARM`
*  `pNext` must be `NULL`

## See Also

reflink:VK_ARM_scheduling_controls, [VkStructureType](VkStructureType.md), `vkCmdSetDispatchParametersARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDispatchParametersARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM](VkPhysicalDeviceSchedulingControlsDispatchParametersPropertiesARM.md), [VkStructureType](VkStructureType.md).
