---
title: "VkVideoEncodeAV1RateControlInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeAV1RateControlInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeAV1RateControlInfoKHR - Structure describing AV1 stream rate control parameters

## C Specification

The `VkVideoEncodeAV1RateControlInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeAV1RateControlInfoKHR {
    VkStructureType                        sType;
    const void*                            pNext;
    VkVideoEncodeAV1RateControlFlagsKHR    flags;
    uint32_t                               gopFrameCount;
    uint32_t                               keyFramePeriod;
    uint32_t                               consecutiveBipredictiveFrameCount;
    uint32_t                               temporalLayerCount;
} VkVideoEncodeAV1RateControlInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkVideoEncodeAV1RateControlFlagBitsKHR`
    specifying AV1 rate control flags.
  * `gopFrameCount` is the number of frames within a [group of pictures (GOP)](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-gop) intended to be used by the application.
    If it is set to 0, the rate control algorithm may assume an
    implementation-dependent GOP length.
    If it is set to `UINT32_MAX`, the GOP length is treated as infinite.
  * `keyFramePeriod` is the interval, in terms of number of frames,
    between two frames with the AV1 frame type
    `STD_VIDEO_AV1_FRAME_TYPE_KEY` (see [key
    frame period](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-key-frame-period)).
    If it is set to 0, the rate control algorithm may assume an
    implementation-dependent key frame period.
    If it is set to `UINT32_MAX`, the key frame period is treated as
    infinite.
  * `consecutiveBipredictiveFrameCount` is the number of consecutive
    frames encoded with
    `VK_VIDEO_ENCODE_AV1_RATE_CONTROL_GROUP_BIPREDICTIVE_KHR` between
    frames encoded with other [rate control
    groups](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control-group) within the [GOP](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-gop).
  * `temporalLayerCount` specifies the number of AV1 temporal layers
    that the application intends to use.

## Description

When an instance of this structure is included in the `pNext` chain of
the `VkVideoCodingControlInfoKHR` structure passed to the
[vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md) command, and
`VkVideoCodingControlInfoKHR`::`flags` includes
`VK_VIDEO_CODING_CONTROL_ENCODE_RATE_CONTROL_BIT_KHR`, the parameters in
this structure are used as guidance for the implementation's rate control
algorithm (see [Video Coding Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding-control)).

### Valid Usage
  * 
    If `flags` contains
    `VK_VIDEO_ENCODE_AV1_RATE_CONTROL_REFERENCE_PATTERN_FLAT_BIT_KHR` or
    `VK_VIDEO_ENCODE_AV1_RATE_CONTROL_REFERENCE_PATTERN_DYADIC_BIT_KHR`,
    then it must also contain
    `VK_VIDEO_ENCODE_AV1_RATE_CONTROL_REGULAR_GOP_BIT_KHR`
  * 
    If `flags` contains
    `VK_VIDEO_ENCODE_AV1_RATE_CONTROL_REFERENCE_PATTERN_FLAT_BIT_KHR`,
    then it must not also contain
    `VK_VIDEO_ENCODE_AV1_RATE_CONTROL_REFERENCE_PATTERN_DYADIC_BIT_KHR`
  * 
    If `flags` contains
    `VK_VIDEO_ENCODE_AV1_RATE_CONTROL_REGULAR_GOP_BIT_KHR`, then
    `gopFrameCount` must be greater than `0`
  * 
    If `keyFramePeriod` is not `0`, then it must be greater than or
    equal to `gopFrameCount`
  * 
    If `consecutiveBipredictiveFrameCount` is not `0`, then it must be
    less than `gopFrameCount`
  * 
    `temporalLayerCount` must be less than or equal to
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxTemporalLayerCount`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used
    video profile

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_RATE_CONTROL_INFO_KHR`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkVideoEncodeAV1RateControlFlagBitsKHR` values

### Structure Chaining
Extends the structures::
  * [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md)
  * `VkVideoCodingControlInfoKHR`

## See Also

reflink:VK_KHR_video_encode_av1, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeAV1RateControlFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeAV1RateControlInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
