---
title: "VkVideoEncodeRateControlInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeRateControlInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeRateControlInfoKHR - Structure to set encode stream rate control parameters

## C Specification

The `VkVideoEncodeRateControlInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeRateControlInfoKHR {
    VkStructureType                                sType;
    const void*                                    pNext;
    VkVideoEncodeRateControlFlagsKHR               flags;
    VkVideoEncodeRateControlModeFlagBitsKHR        rateControlMode;
    uint32_t                                       layerCount;
    const VkVideoEncodeRateControlLayerInfoKHR*    pLayers;
    uint32_t                                       virtualBufferSizeInMs;
    uint32_t                                       initialVirtualBufferSizeInMs;
} VkVideoEncodeRateControlInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `rateControlMode` is a [VkVideoEncodeRateControlModeFlagBitsKHR](VkVideoEncodeRateControlModeFlagBitsKHR.md)
    value specifying the [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes).
  * `layerCount` specifies the number of [rate control layers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-layers) to use.
  * `pLayers` is a pointer to an array of `layerCount`
    [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md) structures, each specifying
    the rate control configuration of the corresponding rate control layer.
  * `virtualBufferSizeInMs` is the size in milliseconds of the virtual
    buffer used by the implementation's rate control algorithm for the
    [leaky bucket model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-leaky-bucket-model), with respect to the
    average bitrate of the stream calculated by summing the values of the
    `averageBitrate` members of the elements of the `pLayers` array.
  * `initialVirtualBufferSizeInMs` is the initial occupancy in
    milliseconds of the virtual buffer used by the implementation's rate
    control algorithm for the [leaky bucket
    model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-leaky-bucket-model).

## Description

If `layerCount` is zero then the values of `virtualBufferSizeInMs`
and `initialVirtualBufferSizeInMs` are ignored.

This structure can be specified in the following places:

  * In the `pNext` chain of [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md) to specify
    the current rate control state expected to be configured when beginning
    a [video coding scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding-scope).
  * In the `pNext` chain of `VkVideoCodingControlInfoKHR` to change
    the rate control configuration of the bound video session.

Including this structure in the `pNext` chain of
`VkVideoCodingControlInfoKHR` and including
`VK_VIDEO_CODING_CONTROL_ENCODE_RATE_CONTROL_BIT_KHR` in
`VkVideoCodingControlInfoKHR`::`flags` enables updating the rate
control configuration of the bound video session.
This replaces the entire rate control configuration of the bound video
session and may reset the state of all enabled rate control layers to an
initial state according to the codec-specific rate control semantics defined
in the corresponding sections listed below.

When `layerCount` is greater than one, multiple
[rate control layers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-layers) are configured, and each
rate control layer is applied to the corresponding video coding layer
identified by the index of the corresponding element of `pLayers`.

  * If the video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then this index
    specifies the H.264 temporal layer ID of the video coding layer the rate
    control layer is applied to.
  * If the video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then this index
    specifies the H.265 temporal ID of the video coding layer the rate
    control layer is applied to.
  * If the video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then this index
    specifies the AV1 temporal ID of the temporal layer the rate control
    layer is applied to.

Additional structures providing codec-specific rate control parameters can
be included in the `pNext` chain of `VkVideoCodingControlInfoKHR`
depending on the [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) the bound video session
was created with.
For further details see:

  * [Video Coding Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding-control)
  * [H.264 Encode Rate Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-rate-control)
  * [H.265 Encode Rate Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-rate-control)
  * [AV1 Encode Rate Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control)

The new rate control configuration takes effect when the corresponding
[vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md) is executed on the device, and only impacts
video encode operations that follow in execution order.

### Valid Usage
  * 
    If `rateControlMode` is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR` or
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then
    `layerCount` must be `0`
  * 
    If `rateControlMode` is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_CBR_BIT_KHR` or
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_VBR_BIT_KHR`, then
    `layerCount` must be greater than `0`
  * 
    If `rateControlMode` is not
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR`, then it must
    specify one of the bits included in
    [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`rateControlModes`, as returned
    by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile
  * 
    `layerCount` member must be less than or equal to
    [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`maxRateControlLayers`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used
    video profile
  * 
    For each element of `pLayers`, its `averageBitrate` member must
    be between `1` and [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`maxBitrate`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    used video profile
  * 
    For each element of `pLayers`, its `maxBitrate` member must be
    between `1` and [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`maxBitrate`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used
    video profile
  * 
    If `rateControlMode` is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_CBR_BIT_KHR`, then for each
    element of `pLayers`, its `averageBitrate` member must equal
    its `maxBitrate` member
  * 
    If `rateControlMode` is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_VBR_BIT_KHR`, then for each
    element of `pLayers`, its `averageBitrate` member must be less
    than or equal to its `maxBitrate` member
  * 
    If `layerCount` is not zero, then `virtualBufferSizeInMs` must
    be greater than zero
  * 
    If `layerCount` is not zero, then `initialVirtualBufferSizeInMs`
    must be less than or equal to `virtualBufferSizeInMs`
  * 
    If the `videoCodecOperation` of the used video profile is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, the `pNext`
    chain this structure is included in also includes an instance of the
    [VkVideoEncodeH264RateControlInfoKHR](VkVideoEncodeH264RateControlInfoKHR.md) structure, and
    `layerCount` is greater than `1`, then `layerCount` must equal
    [VkVideoEncodeH264RateControlInfoKHR](VkVideoEncodeH264RateControlInfoKHR.md)::`temporalLayerCount`
  * 
    If the `videoCodecOperation` of the used video profile is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, the `pNext`
    chain this structure is included in also includes an instance of the
    [VkVideoEncodeH265RateControlInfoKHR](VkVideoEncodeH265RateControlInfoKHR.md) structure, and
    `layerCount` is greater than `1`, then `layerCount` must equal
    [VkVideoEncodeH265RateControlInfoKHR](VkVideoEncodeH265RateControlInfoKHR.md)::`subLayerCount`
  * 
    If the `videoCodecOperation` of the used video profile is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, the `pNext` chain
    this structure is included in also includes an instance of the
    [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md) structure, and `layerCount`
    is greater than `1`, then `layerCount` must equal
    [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md)::`temporalLayerCount`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_RATE_CONTROL_INFO_KHR`
*  `flags` must be `0`
*  If `rateControlMode` is not `0`, `rateControlMode` must be a valid [VkVideoEncodeRateControlModeFlagBitsKHR](VkVideoEncodeRateControlModeFlagBitsKHR.md) value
*  If `layerCount` is not `0`, `pLayers` must be a valid pointer to an array of `layerCount` valid [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md) structures

### Structure Chaining
Extends the structures::
  * [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md)
  * `VkVideoCodingControlInfoKHR`

## See Also

reflink:VK_KHR_video_encode_queue, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeRateControlFlagsKHR, [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md), [VkVideoEncodeRateControlModeFlagBitsKHR](VkVideoEncodeRateControlModeFlagBitsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeRateControlInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md), [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), [VkVideoEncodeH264RateControlInfoKHR](VkVideoEncodeH264RateControlInfoKHR.md), [VkVideoEncodeH265RateControlInfoKHR](VkVideoEncodeH265RateControlInfoKHR.md), [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md), [VkVideoEncodeRateControlModeFlagBitsKHR](VkVideoEncodeRateControlModeFlagBitsKHR.md), [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
