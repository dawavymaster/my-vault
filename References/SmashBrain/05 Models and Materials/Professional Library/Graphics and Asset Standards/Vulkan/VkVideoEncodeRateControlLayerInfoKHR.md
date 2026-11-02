---
title: "VkVideoEncodeRateControlLayerInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeRateControlLayerInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeRateControlLayerInfoKHR - Structure to set encode per-layer rate control parameters

## C Specification

The `VkVideoEncodeRateControlLayerInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeRateControlLayerInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint64_t           averageBitrate;
    uint64_t           maxBitrate;
    uint32_t           frameRateNumerator;
    uint32_t           frameRateDenominator;
} VkVideoEncodeRateControlLayerInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is a pointer to a structure extending this structure.
  * `averageBitrate` is the average [bitrate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-bitrate) to be
    targeted by the implementation's rate control algorithm.
  * `maxBitrate` is the peak [bitrate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-bitrate) to be targeted
    by the implementation's rate control algorithm.
  * `frameRateNumerator` is the numerator of the frame rate assumed by
    the implementation's rate control algorithm.
  * `frameRateDenominator` is the denominator of the frame rate assumed
    by the implementation's rate control algorithm.

## Description

**NOTE**
The ability of the implementation's rate control algorithm to be able to
match the requested average and/or peak bitrates may be limited by the set
of other codec-independent and codec-specific rate control parameters
specified by the application, the input content, as well as the application
conforming to the rate control guidance provided to the implementation, as
described [earlier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control).

Additional structures providing codec-specific rate control parameters can
be included in the `pNext` chain of
`VkVideoEncodeRateControlLayerInfoKHR` depending on the
[video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) the bound video session was created with.
For further details see:

  * [Video Coding Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding-control)
  * [H.264 Encode Rate Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-rate-control)
  * [H.265 Encode Rate Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-rate-control)
  * [AV1 Encode Rate Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control)

### Valid Usage
  * 
    `frameRateNumerator` must be greater than zero
  * 
    `frameRateDenominator` must be greater than zero

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_RATE_CONTROL_LAYER_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkVideoEncodeAV1RateControlLayerInfoKHR](VkVideoEncodeAV1RateControlLayerInfoKHR.md), [VkVideoEncodeH264RateControlLayerInfoKHR](VkVideoEncodeH264RateControlLayerInfoKHR.md), or [VkVideoEncodeH265RateControlLayerInfoKHR](VkVideoEncodeH265RateControlLayerInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_video_encode_queue, [VkStructureType](VkStructureType.md), [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeRateControlLayerInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeAV1RateControlLayerInfoKHR](VkVideoEncodeAV1RateControlLayerInfoKHR.md), [VkVideoEncodeH264RateControlLayerInfoKHR](VkVideoEncodeH264RateControlLayerInfoKHR.md), [VkVideoEncodeH265RateControlLayerInfoKHR](VkVideoEncodeH265RateControlLayerInfoKHR.md), [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md).
