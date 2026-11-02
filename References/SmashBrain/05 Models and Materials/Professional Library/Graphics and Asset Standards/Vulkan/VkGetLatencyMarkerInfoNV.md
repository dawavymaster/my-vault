---
title: "VkGetLatencyMarkerInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkGetLatencyMarkerInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGetLatencyMarkerInfoNV - Structure specifying the parameters of vkGetLatencyTimingsNV

## C Specification

The `VkGetLatencyMarkerInfoNV` structure is defined as:

```c
typedef struct VkGetLatencyMarkerInfoNV {
    VkStructureType                   sType;
    const void*                       pNext;
    uint32_t                          timingCount;
    VkLatencyTimingsFrameReportNV*    pTimings;
} VkGetLatencyMarkerInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is either `NULL` or a pointer to a structure extending this
    structure.
  * `timingCount` is an integer related to the number of previous frames
    of latency data available or queried, as described below.
  * `pTimings` is either `NULL` or a pointer to an array of
    [VkLatencyTimingsFrameReportNV](VkLatencyTimingsFrameReportNV.md) structures.

## Description

If `pTimings` is `NULL` then the maximum number of queryable frame data
is returned in `timingCount`.
Otherwise, `timingCount` must be set by the application to the number
of elements in the `pTimings` array, and on return is overwritten with
the number of values actually written to `pTimings`.
The elements of `pTimings` are arranged in the order they were requested
in, with the oldest data in the first entry.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GET_LATENCY_MARKER_INFO_NV`
*  If `timingCount` is not `0`, and `pTimings` is not `NULL`, `pTimings` must be a valid pointer to an array of `timingCount` [VkLatencyTimingsFrameReportNV](VkLatencyTimingsFrameReportNV.md) structures

## See Also

reflink:VK_NV_low_latency2, [VkLatencyTimingsFrameReportNV](VkLatencyTimingsFrameReportNV.md), [VkStructureType](VkStructureType.md), `vkGetLatencyTimingsNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGetLatencyMarkerInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkLatencyTimingsFrameReportNV](VkLatencyTimingsFrameReportNV.md), [VkStructureType](VkStructureType.md).
