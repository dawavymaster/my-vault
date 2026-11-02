---
title: "VkVideoEncodeUsageFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeUsageFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeUsageFlagBitsKHR - Video encode usage flags

## C Specification

The following bits can be specified in
[VkVideoEncodeUsageInfoKHR](VkVideoEncodeUsageInfoKHR.md)::`videoUsageHints` as a hint about the
video encode use case:

```c
typedef enum VkVideoEncodeUsageFlagBitsKHR {
    VK_VIDEO_ENCODE_USAGE_DEFAULT_KHR = 0,
    VK_VIDEO_ENCODE_USAGE_TRANSCODING_BIT_KHR = 0x00000001,
    VK_VIDEO_ENCODE_USAGE_STREAMING_BIT_KHR = 0x00000002,
    VK_VIDEO_ENCODE_USAGE_RECORDING_BIT_KHR = 0x00000004,
    VK_VIDEO_ENCODE_USAGE_CONFERENCING_BIT_KHR = 0x00000008,
} VkVideoEncodeUsageFlagBitsKHR;
```

## Description

  * `VK_VIDEO_ENCODE_USAGE_TRANSCODING_BIT_KHR` specifies that video
    encoding is intended to be used in conjunction with video decoding to
    transcode a video bitstream with the same and/or different codecs.
  * `VK_VIDEO_ENCODE_USAGE_STREAMING_BIT_KHR` specifies that video
    encoding is intended to be used to produce a video bitstream that is
    expected to be sent as a continuous flow over network.
  * `VK_VIDEO_ENCODE_USAGE_RECORDING_BIT_KHR` specifies that video
    encoding is intended to be used for real-time recording for offline
    consumption.
  * `VK_VIDEO_ENCODE_USAGE_CONFERENCING_BIT_KHR` specifies that video
    encoding is intended to be used in a video conferencing scenario.

**NOTE**
There are no restrictions on the combination of bits that can be specified
by the application.
However, applications should use reasonable combinations in order for the
implementation to be able to select the most appropriate mode of operation
for the particular use case.

## See Also

reflink:VK_KHR_video_encode_queue, tlink:VkVideoEncodeUsageFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeUsageFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkVideoEncodeUsageInfoKHR](VkVideoEncodeUsageInfoKHR.md).
