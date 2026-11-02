---
title: "VkLatencyMarkerNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkLatencyMarkerNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkLatencyMarkerNV - Structure used to mark different points in latency

## C Specification

The `VkLatencyMarkerNV` enum is defined as:

```c
typedef enum VkLatencyMarkerNV {
    VK_LATENCY_MARKER_SIMULATION_START_NV = 0,
    VK_LATENCY_MARKER_SIMULATION_END_NV = 1,
    VK_LATENCY_MARKER_RENDERSUBMIT_START_NV = 2,
    VK_LATENCY_MARKER_RENDERSUBMIT_END_NV = 3,
    VK_LATENCY_MARKER_PRESENT_START_NV = 4,
    VK_LATENCY_MARKER_PRESENT_END_NV = 5,
    VK_LATENCY_MARKER_INPUT_SAMPLE_NV = 6,
    VK_LATENCY_MARKER_TRIGGER_FLASH_NV = 7,
    VK_LATENCY_MARKER_OUT_OF_BAND_RENDERSUBMIT_START_NV = 8,
    VK_LATENCY_MARKER_OUT_OF_BAND_RENDERSUBMIT_END_NV = 9,
    VK_LATENCY_MARKER_OUT_OF_BAND_PRESENT_START_NV = 10,
    VK_LATENCY_MARKER_OUT_OF_BAND_PRESENT_END_NV = 11,
} VkLatencyMarkerNV;
```

## Description

The members of the `VkLatencyMarkerNV` are used as arguments for
[vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md) in the use cases described below:

  * `VK_LATENCY_MARKER_SIMULATION_START_NV` should be called at the
    start of the simulation execution each frame, but after the call to
    [vkLatencySleepNV](vkLatencySleepNV.md).
  * `VK_LATENCY_MARKER_SIMULATION_END_NV` should be called at the end
    of the simulation execution each frame.
  * `VK_LATENCY_MARKER_RENDERSUBMIT_START_NV` should be called at the
    beginning of the render submission execution each frame.
    This should be wherever Vulkan API calls are made and must not span
    into asynchronous rendering.
  * `VK_LATENCY_MARKER_RENDERSUBMIT_END_NV` should be called at the end
    of the render submission execution each frame.
  * `VK_LATENCY_MARKER_PRESENT_START_NV` should be called just before
    the [vkQueuePresentKHR](vkQueuePresentKHR.md) call requesting presentation of an
    application-rendered frame.
  * `VK_LATENCY_MARKER_PRESENT_END_NV` should be called when that
    [vkQueuePresentKHR](vkQueuePresentKHR.md) call returns.
    This may be used to delimit workload submissions between
    application-rendered frames according to the rules defined in
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution).
  * `VK_LATENCY_MARKER_INPUT_SAMPLE_NV` should be called just before
    the application gathers input data.
  * `VK_LATENCY_MARKER_TRIGGER_FLASH_NV` should be called anywhere
    between `VK_LATENCY_MARKER_SIMULATION_START_NV` and
    `VK_LATENCY_MARKER_SIMULATION_END_NV` whenever a left mouse click
    occurs.

**NOTE**
The `VK_LATENCY_MARKER_OUT_OF_BAND_RENDERSUBMIT_START_NV`,
`VK_LATENCY_MARKER_OUT_OF_BAND_RENDERSUBMIT_END_NV`,
`VK_LATENCY_MARKER_OUT_OF_BAND_PRESENT_START_NV`, and
`VK_LATENCY_MARKER_OUT_OF_BAND_PRESENT_END_NV` markers are not intended
for use by typical applications.
See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#low-latency2-frame-attribution) for information on how the
implementation interprets these markers.

**NOTE**
Intermediate layers, such as frame-generation implementations, may defer or
replace [vkQueuePresentKHR](vkQueuePresentKHR.md) calls.
Such layers should leave the original
`VK_LATENCY_MARKER_PRESENT_START_NV` and
`VK_LATENCY_MARKER_PRESENT_END_NV` markers in place and emit
`VK_LATENCY_MARKER_OUT_OF_BAND_PRESENT_START_NV` and
`VK_LATENCY_MARKER_OUT_OF_BAND_PRESENT_END_NV` markers surrounding each
of their [vkQueuePresentKHR](vkQueuePresentKHR.md) calls.

## See Also

reflink:VK_NV_low_latency2, `VkSetLatencyMarkerInfoNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkLatencyMarkerNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkLatencySleepNV](vkLatencySleepNV.md), [vkQueuePresentKHR](vkQueuePresentKHR.md), [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md).
