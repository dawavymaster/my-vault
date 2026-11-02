---
title: "VkSwapchainTimingPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainTimingPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSwapchainTimingPropertiesEXT - Structure containing the RC duration of a display

## C Specification

The `VkSwapchainTimingPropertiesEXT` structure is defined as:

```c
typedef struct VkSwapchainTimingPropertiesEXT {
    VkStructureType    sType;
    void*              pNext;
    uint64_t           refreshDuration;
    uint64_t           refreshInterval;
} VkSwapchainTimingPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `refreshDuration` is zero or an indication of the duration of a
    refresh cycle.
  * `refreshInterval` is zero or a duration in nanoseconds indicating
    the interval between refresh cycle durations.

## Description

If `refreshDuration` is zero, the presentation engine is not able to
determine the duration of the refresh cycle.
Similarly, if `refreshInterval` is zero, the presentation engine is not
able to determine whether it is operating in VRR mode.

Otherwise, if `refreshInterval` is the same as `refreshDuration`,
the presentation engine is operating in FRR mode.
In this case, `refreshDuration` is the number of nanoseconds from the
start of one refresh cycle to the start of the next refresh cycle.

If `refreshInterval` is `UINT64_MAX`, the presentation engine is
operating in VRR mode, and `refreshDuration` is the minimum number of
nanoseconds from the start of one refresh cycle to the start of the next
refresh cycle.

If `refreshDuration` and `refreshInterval` are not zero,
`refreshInterval` is a factor of `refreshDuration`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_TIMING_PROPERTIES_EXT`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_present_timing, [VkStructureType](VkStructureType.md), [vkGetSwapchainTimingPropertiesEXT](vkGetSwapchainTimingPropertiesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainTimingPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetSwapchainTimingPropertiesEXT](vkGetSwapchainTimingPropertiesEXT.md).
