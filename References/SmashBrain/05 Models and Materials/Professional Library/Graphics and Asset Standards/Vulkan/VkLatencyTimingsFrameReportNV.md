---
title: "VkLatencyTimingsFrameReportNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkLatencyTimingsFrameReportNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLatencyTimingsFrameReportNV - Structure containing latency data

## C Specification

The `VkLatencyTimingsFrameReportNV` structure describes latency data
returned by `vkGetLatencyTimingsNV`.

```c
typedef struct VkLatencyTimingsFrameReportNV {
    VkStructureType    sType;
    void*              pNext;
    uint64_t           presentID;
    uint64_t           inputSampleTimeUs;
    uint64_t           simStartTimeUs;
    uint64_t           simEndTimeUs;
    uint64_t           renderSubmitStartTimeUs;
    uint64_t           renderSubmitEndTimeUs;
    uint64_t           presentStartTimeUs;
    uint64_t           presentEndTimeUs;
    uint64_t           driverStartTimeUs;
    uint64_t           driverEndTimeUs;
    uint64_t           osRenderQueueStartTimeUs;
    uint64_t           osRenderQueueEndTimeUs;
    uint64_t           gpuRenderStartTimeUs;
    uint64_t           gpuRenderEndTimeUs;
} VkLatencyTimingsFrameReportNV;
```

## Members

The members of the `VkLatencyTimingsFrameReportNV` structure describe
the following:

## Description

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentID` is the application-defined identifier of the
    application-rendered frame described by this structure.
    It is the same value that the application passes to
    [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) via
    `VkSetLatencyMarkerInfoNV`::`presentID`.
    It is not related to presentIds passed via
[VkPresentIdKHR](VkPresentIdKHR.md)::`pPresentIds` or
[VkPresentId2KHR](VkPresentId2KHR.md)::`pPresentIds`.
  * `simStartTimeUs` is the timestamp written when
    [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) is called with the [VkLatencyMarkerNV](VkLatencyMarkerNV.md)
    enum `VK_LATENCY_MARKER_SIMULATION_START_NV`.
  * `simEndTimeUs` is the timestamp written when
    [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) is called with the [VkLatencyMarkerNV](VkLatencyMarkerNV.md)
    enum `VK_LATENCY_MARKER_SIMULATION_END_NV`.
  * `renderStartTimeUs` is the timestamp written when
    [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) is called with the [VkLatencyMarkerNV](VkLatencyMarkerNV.md)
    enum `VK_LATENCY_MARKER_RENDERSUBMIT_START_NV`.
  * `renderEndTimeUs` is the timestamp written when
    [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) is called with the [VkLatencyMarkerNV](VkLatencyMarkerNV.md)
    enum `VK_LATENCY_MARKER_RENDERSUBMIT_END_NV`.
  * `presentStartTimeUs` is the timestamp written when
    [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) is called with the [VkLatencyMarkerNV](VkLatencyMarkerNV.md)
    enum `VK_LATENCY_MARKER_PRESENT_START_NV`.
  * `presentEndTimeUs` is the timestamp written when
    [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) is called with the [VkLatencyMarkerNV](VkLatencyMarkerNV.md)
    enum `VK_LATENCY_MARKER_PRESENT_END_NV`.
  * `driverStartTimeUs` is the timestamp written when the first
    [vkQueueSubmit](vkQueueSubmit.md) for the frame is called.
  * `driverEndTimeUs` is the timestamp written when the final
    [vkQueueSubmit](vkQueueSubmit.md) hands off from the Vulkan Driver.
  * `osRenderQueueStartTimeUs` is the timestamp written when the final
    [vkQueueSubmit](vkQueueSubmit.md) hands off from the Vulkan Driver.
  * `osRenderQueueEndTimeUs` is the timestamp written when the first
    submission reaches the GPU.
  * `gpuRenderStartTimeUs` is the timestamp written when the first
    submission reaches the GPU.
  * `gpuRenderEndTimeUs` is the timestamp written when the final
    submission finishes on the GPU for the frame.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_LATENCY_TIMINGS_FRAME_REPORT_NV`

## See Also

reflink:VK_NV_low_latency2, [VkGetLatencyMarkerInfoNV](VkGetLatencyMarkerInfoNV.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLatencyTimingsFrameReportNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGetLatencyMarkerInfoNV](VkGetLatencyMarkerInfoNV.md), [VkLatencyMarkerNV](VkLatencyMarkerNV.md), [VkPresentId2KHR](VkPresentId2KHR.md), [VkPresentIdKHR](VkPresentIdKHR.md), [VkStructureType](VkStructureType.md), [vkQueueSubmit](vkQueueSubmit.md), [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md).
