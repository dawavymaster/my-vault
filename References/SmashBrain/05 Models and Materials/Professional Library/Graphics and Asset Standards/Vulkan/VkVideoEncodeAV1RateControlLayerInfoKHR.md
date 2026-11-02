---
title: "VkVideoEncodeAV1RateControlLayerInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeAV1RateControlLayerInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeAV1RateControlLayerInfoKHR - Structure describing AV1 per-layer rate control parameters

## C Specification

The `VkVideoEncodeAV1RateControlLayerInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeAV1RateControlLayerInfoKHR {
    VkStructureType                 sType;
    const void*                     pNext;
    VkBool32                        useMinQIndex;
    VkVideoEncodeAV1QIndexKHR       minQIndex;
    VkBool32                        useMaxQIndex;
    VkVideoEncodeAV1QIndexKHR       maxQIndex;
    VkBool32                        useMaxFrameSize;
    VkVideoEncodeAV1FrameSizeKHR    maxFrameSize;
} VkVideoEncodeAV1RateControlLayerInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `useMinQIndex` indicates whether the quantizer index values
    determined by rate control will be clamped to the lower bounds on the
    quantizer index values specified in `minQIndex`.
  * `minQIndex` specifies the lower bounds on the quantizer index
    values, for each [rate control group](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control-group),
    that the implementation's rate control algorithm will use when
    `useMinQIndex` is set to `VK_TRUE`.
  * `useMaxQIndex` indicates whether the quantizer index values
    determined by rate control will be clamped to the upper bounds on the
    quantizer index values specified in `maxQIndex`.
  * `maxQIndex` specifies the upper bounds on the quantizer index
    values, for each [rate control group](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control-group),
    that the implementation's rate control algorithm will use when
    `useMaxQIndex` is set to `VK_TRUE`.
  * `useMaxFrameSize` indicates whether the implementation's rate
    control algorithm should use the values specified in `maxFrameSize`
    as the upper bounds on the encoded frame size for each
    [rate control group](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control-group).
  * `maxFrameSize` specifies the upper bounds on the encoded frame size,
    for each [rate control group](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control-group), when
    `useMaxFrameSize` is set to `VK_TRUE`.

## Description

When used, the values in `minQIndex` and `maxQIndex` guarantee that
the effective quantizer index values used by the implementation will respect
those lower and upper bounds, respectively.
However, limiting the range of quantizer index values that the
implementation is able to use will also limit the capabilities of the
implementation's rate control algorithm to comply to other constraints.
In particular, the implementation may not be able to comply to the
following:

  * The average and/or peak [bitrate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-bitrate) values to be used for
    the encoded bitstream specified in the `averageBitrate` and
    `maxBitrate` members of the
    [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md) structure.
  * The upper bounds on the encoded frame size, for each
    [rate control group](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-rate-control-group), specified in the
    `maxFrameSize` member of
    `VkVideoEncodeAV1RateControlLayerInfoKHR`.

**NOTE**
In general, applications need to configure rate control parameters
appropriately in order to be able to get the desired rate control behavior,
as described in the [Video Encode Rate Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control)
section.

When an instance of this structure is included in the `pNext` chain of a
[VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md) structure specified in one of the
elements of the `pLayers` array member of the
[VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) structure passed to the
[vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md) command,
`VkVideoCodingControlInfoKHR`::`flags` includes
`VK_VIDEO_CODING_CONTROL_ENCODE_RATE_CONTROL_BIT_KHR`, and the bound
video session was created with the video codec operation
`VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, it specifies the
AV1-specific rate control parameters of the rate control layer corresponding
to that element of `pLayers`.

### Valid Usage
  * 
    If `useMinQIndex` is `VK_TRUE`, then the `intraQIndex`,
    `predictiveQIndex`, and `bipredictiveQIndex` members of
    `minQIndex` must all be between
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`minQIndex` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxQIndex`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video profile
  * 
    If `useMinQIndex` is `VK_TRUE` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_AV1_CAPABILITY_PER_RATE_CONTROL_GROUP_MIN_MAX_Q_INDEX_BIT_KHR`,
    then the `intraQIndex`, `predictiveQIndex`, and
    `bipredictiveQIndex` members of `minQIndex` must all specify
    the same value
  * 
    If `useMaxQIndex` is `VK_TRUE`, then the `intraQIndex`,
    `predictiveQIndex`, and `bipredictiveQIndex` members of
    `maxQIndex` must all be between
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`minQIndex` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxQIndex`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video profile
  * 
    If `useMaxQIndex` is `VK_TRUE` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_AV1_CAPABILITY_PER_RATE_CONTROL_GROUP_MIN_MAX_Q_INDEX_BIT_KHR`,
    then the `intraQIndex`, `predictiveQIndex`, and
    `bipredictiveQIndex` members of `maxQIndex` must all specify
    the same value
  * 
    If `useMinQIndex` and `useMaxQIndex` are both `VK_TRUE`,
    then the `intraQIndex`, `predictiveQIndex`, and
    `bipredictiveQIndex` members of `minQIndex` must all be less
    than or equal to the respective members of `maxQIndex`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_RATE_CONTROL_LAYER_INFO_KHR`
*  `minQIndex` must be a valid `VkVideoEncodeAV1QIndexKHR` structure
*  `maxQIndex` must be a valid `VkVideoEncodeAV1QIndexKHR` structure
*  `maxFrameSize` must be a valid `VkVideoEncodeAV1FrameSizeKHR` structure

### Structure Chaining
Extends the structure::
  * [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_av1, `VkBool32`, [VkStructureType](VkStructureType.md), `VkVideoEncodeAV1FrameSizeKHR`, `VkVideoEncodeAV1QIndexKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeAV1RateControlLayerInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md), [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md), [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
