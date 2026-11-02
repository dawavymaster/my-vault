---
title: "VkVideoEncodeTuningModeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeTuningModeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeTuningModeKHR - Video encode tuning mode

## C Specification

Possible video encode tuning mode values are as follows:

```c
typedef enum VkVideoEncodeTuningModeKHR {
    VK_VIDEO_ENCODE_TUNING_MODE_DEFAULT_KHR = 0,
    VK_VIDEO_ENCODE_TUNING_MODE_HIGH_QUALITY_KHR = 1,
    VK_VIDEO_ENCODE_TUNING_MODE_LOW_LATENCY_KHR = 2,
    VK_VIDEO_ENCODE_TUNING_MODE_ULTRA_LOW_LATENCY_KHR = 3,
    VK_VIDEO_ENCODE_TUNING_MODE_LOSSLESS_KHR = 4,
} VkVideoEncodeTuningModeKHR;
```

## Description

  * `VK_VIDEO_ENCODE_TUNING_MODE_DEFAULT_KHR` specifies the default
    tuning mode.
  * `VK_VIDEO_ENCODE_TUNING_MODE_HIGH_QUALITY_KHR` specifies that video
    encoding is tuned for high quality.
    When using this tuning mode, the implementation may compromise the
    latency of video encoding operations to improve quality.
  * `VK_VIDEO_ENCODE_TUNING_MODE_LOW_LATENCY_KHR` specifies that video
    encoding is tuned for low latency.
    When using this tuning mode, the implementation may compromise quality
    to increase the performance and lower the latency of video encode
    operations.
  * `VK_VIDEO_ENCODE_TUNING_MODE_ULTRA_LOW_LATENCY_KHR` specifies that
    video encoding is tuned for ultra-low latency.
    When using this tuning mode, the implementation may compromise quality
    to maximize the performance and minimize the latency of video encoding
    operations.
  * `VK_VIDEO_ENCODE_TUNING_MODE_LOSSLESS_KHR` specifies that video
    encoding is tuned for lossless encoding.
    When using this tuning mode, video encode operations produce lossless
    output.

## See Also

reflink:VK_KHR_video_encode_queue, [VkVideoEncodeUsageInfoKHR](VkVideoEncodeUsageInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeTuningModeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkVideoEncodeUsageInfoKHR](VkVideoEncodeUsageInfoKHR.md).
