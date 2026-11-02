---
title: "VkVideoEncodeH264RateControlInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH264RateControlInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH264RateControlInfoKHR - Structure describing H.264 stream rate control parameters

## C Specification

The `VkVideoEncodeH264RateControlInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeH264RateControlInfoKHR {
    VkStructureType                         sType;
    const void*                             pNext;
    VkVideoEncodeH264RateControlFlagsKHR    flags;
    uint32_t                                gopFrameCount;
    uint32_t                                idrPeriod;
    uint32_t                                consecutiveBFrameCount;
    uint32_t                                temporalLayerCount;
} VkVideoEncodeH264RateControlInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of
    [VkVideoEncodeH264RateControlFlagBitsKHR](VkVideoEncodeH264RateControlFlagBitsKHR.md) specifying H.264 rate
    control flags.
  * `gopFrameCount` is the number of frames within a [group of pictures (GOP)](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-gop) intended to be used by the application.
    If it is 0, the rate control algorithm may assume an
    implementation-dependent GOP length.
    If it is `UINT32_MAX`, the GOP length is treated as infinite.
  * `idrPeriod` is the interval, in terms of number of frames, between
    two [IDR frames](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-idr-pic) (see [IDR
    period](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-idr-period)).
    If it is 0, the rate control algorithm may assume an
    implementation-dependent IDR period.
    If it is `UINT32_MAX`, the IDR period is treated as infinite.
  * `consecutiveBFrameCount` is the number of consecutive B frames
    between I and/or P frames within the [GOP](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-gop).
  * `temporalLayerCount` specifies the number of H.264 temporal layers
    that the application intends to use.

## Description

When an instance of this structure is included in the `pNext` chain of
the `VkVideoCodingControlInfoKHR` structure passed to the
[vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md) command, and
`VkVideoCodingControlInfoKHR`::`flags` includes
`VK_VIDEO_CODING_CONTROL_ENCODE_RATE_CONTROL_BIT_KHR`, the parameters in
this structure are used as guidance for the implementation's rate control
algorithm (see [Video Coding Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding-control)).

If `flags` includes
`VK_VIDEO_ENCODE_H264_RATE_CONTROL_ATTEMPT_HRD_COMPLIANCE_BIT_KHR`, then
the rate control state is reset to an initial state to meet HRD compliance
requirements.
Otherwise the new rate control state may be applied without a reset
depending on the implementation and the specified rate control parameters.

**NOTE**
It would be possible to infer the picture type to be used when encoding a
frame, on the basis of the values provided for `consecutiveBFrameCount`,
`idrPeriod`, and `gopFrameCount`, but this inferred picture type
will not be used by implementations to override the picture type provided to
the video encode operation.

### Valid Usage
  * 
    If [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_HRD_COMPLIANCE_BIT_KHR`, then
    `flags` must not contain
    `VK_VIDEO_ENCODE_H264_RATE_CONTROL_ATTEMPT_HRD_COMPLIANCE_BIT_KHR`
  * 
    If `flags` contains
    `VK_VIDEO_ENCODE_H264_RATE_CONTROL_REFERENCE_PATTERN_FLAT_BIT_KHR`
    or
    `VK_VIDEO_ENCODE_H264_RATE_CONTROL_REFERENCE_PATTERN_DYADIC_BIT_KHR`,
    then it must also contain
    `VK_VIDEO_ENCODE_H264_RATE_CONTROL_REGULAR_GOP_BIT_KHR`
  * 
    If `flags` contains
    `VK_VIDEO_ENCODE_H264_RATE_CONTROL_REFERENCE_PATTERN_FLAT_BIT_KHR`,
    then it must not also contain
    `VK_VIDEO_ENCODE_H264_RATE_CONTROL_REFERENCE_PATTERN_DYADIC_BIT_KHR`
  * 
    If `flags` contains
    `VK_VIDEO_ENCODE_H264_RATE_CONTROL_REGULAR_GOP_BIT_KHR`, then
    `gopFrameCount` must be greater than `0`
  * 
    If `idrPeriod` is not `0`, then it must be greater than or equal to
    `gopFrameCount`
  * 
    If `consecutiveBFrameCount` is not `0`, then it must be less than
    `gopFrameCount`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H264_RATE_CONTROL_INFO_KHR`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkVideoEncodeH264RateControlFlagBitsKHR](VkVideoEncodeH264RateControlFlagBitsKHR.md) values

### Structure Chaining
Extends the structures::
  * [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md)
  * `VkVideoCodingControlInfoKHR`

## See Also

reflink:VK_KHR_video_encode_h264, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeH264RateControlFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH264RateControlInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md), [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH264RateControlFlagBitsKHR](VkVideoEncodeH264RateControlFlagBitsKHR.md), [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
