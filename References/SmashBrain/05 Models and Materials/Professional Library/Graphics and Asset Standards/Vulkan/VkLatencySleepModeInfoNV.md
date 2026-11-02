---
title: "VkLatencySleepModeInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkLatencySleepModeInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLatencySleepModeInfoNV - Structure to set low latency mode

## C Specification

The `VkLatencySleepModeInfoNV` structure is defined as:

```c
typedef struct VkLatencySleepModeInfoNV {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           lowLatencyMode;
    VkBool32           lowLatencyBoost;
    uint32_t           minimumIntervalUs;
} VkLatencySleepModeInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `lowLatencyMode` is the toggle to enable or disable low latency
    mode.
  * `lowLatencyBoost` allows an application to hint to the GPU to
    increase performance to provide additional latency savings at a cost of
    increased power consumption.
  * `minimumIntervalUs` is the microseconds between
    [vkQueuePresentKHR](vkQueuePresentKHR.md) calls for a given swapchain that
    [vkLatencySleepNV](vkLatencySleepNV.md) will enforce.

## Description

If `lowLatencyMode` is `VK_FALSE`, `lowLatencyBoost` will still
hint to the GPU to increase its power state and [vkLatencySleepNV](vkLatencySleepNV.md) will
still enforce `minimumIntervalUs` between [vkQueuePresentKHR](vkQueuePresentKHR.md) calls.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_LATENCY_SLEEP_MODE_INFO_NV`

## See Also

reflink:VK_NV_low_latency2, `VkBool32`, [VkStructureType](VkStructureType.md), [vkSetLatencySleepModeNV](vkSetLatencySleepModeNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLatencySleepModeInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkLatencySleepNV](vkLatencySleepNV.md), [vkQueuePresentKHR](vkQueuePresentKHR.md), [vkSetLatencySleepModeNV](vkSetLatencySleepModeNV.md).
