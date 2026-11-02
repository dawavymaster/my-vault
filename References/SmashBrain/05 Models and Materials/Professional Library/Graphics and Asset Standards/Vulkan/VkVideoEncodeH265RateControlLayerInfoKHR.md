---
title: "VkVideoEncodeH265RateControlLayerInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH265RateControlLayerInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH265RateControlLayerInfoKHR - Structure describing H.265 per-layer rate control parameters

## C Specification

The `VkVideoEncodeH265RateControlLayerInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeH265RateControlLayerInfoKHR {
    VkStructureType                  sType;
    const void*                      pNext;
    VkBool32                         useMinQp;
    VkVideoEncodeH265QpKHR           minQp;
    VkBool32                         useMaxQp;
    VkVideoEncodeH265QpKHR           maxQp;
    VkBool32                         useMaxFrameSize;
    VkVideoEncodeH265FrameSizeKHR    maxFrameSize;
} VkVideoEncodeH265RateControlLayerInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `useMinQp` indicates whether the QP values determined by rate
    control will be clamped to the lower bounds on the QP values specified
    in `minQp`.
  * `minQp` specifies the lower bounds on the QP values, for each
    picture type, that the implementation's rate control algorithm will use
    when `useMinQp` is `VK_TRUE`.
  * `useMaxQp` indicates whether the QP values determined by rate
    control will be clamped to the upper bounds on the QP values specified
    in `maxQp`.
  * `maxQp` specifies the upper bounds on the QP values, for each
    picture type, that the implementation's rate control algorithm will use
    when `useMaxQp` is `VK_TRUE`.
  * `useMaxFrameSize` indicates whether the implementation's rate
    control algorithm should use the values specified in `maxFrameSize`
    as the upper bounds on the encoded frame size for each picture type.
  * `maxFrameSize` specifies the upper bounds on the encoded frame size,
    for each picture type, when `useMaxFrameSize` is `VK_TRUE`.

## Description

When used, the values in `minQp` and `maxQp` guarantee that the
effective QP values used by the implementation will respect those lower and
upper bounds, respectively.
However, limiting the range of QP values that the implementation is able to
use will also limit the capabilities of the implementation's rate control
algorithm to comply to other constraints.
In particular, the implementation may not be able to comply to the
following:

  * The average and/or peak [bitrate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-bitrate) values to be used for
    the encoded bitstream specified in the `averageBitrate` and
    `maxBitrate` members of the
    [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md) structure.
  * The upper bounds on the encoded frame size, for each picture type,
    specified in the `maxFrameSize` member of
    `VkVideoEncodeH265RateControlLayerInfoKHR`.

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
`VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, it specifies the
H.265-specific rate control parameters of the rate control layer
corresponding to that element of `pLayers`.

### Valid Usage
  * 
    If `useMinQp` is `VK_TRUE`, then the `qpI`, `qpP`, and
    `qpB` members of `minQp` must all be between
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`minQp` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxQp`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video profile
  * 
    If `useMaxQp` is `VK_TRUE`, then the `qpI`, `qpP`, and
    `qpB` members of `maxQp` must all be between
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`minQp` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxQp`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video profile
  * 
    If `useMinQp` is `VK_TRUE` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_PER_PICTURE_TYPE_MIN_MAX_QP_BIT_KHR`,
    then the `qpI`, `qpP`, and `qpB` members of `minQp`
    must all specify the same value
  * 
    If `useMaxQp` is `VK_TRUE` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_PER_PICTURE_TYPE_MIN_MAX_QP_BIT_KHR`,
    then the `qpI`, `qpP`, and `qpB` members of `maxQp`
    must all specify the same value
  * 
    If `useMinQp` and `useMaxQp` are both `VK_TRUE`, then the
    `qpI`, `qpP`, and `qpB` members of `minQp` must all be
    less than or equal to the respective members of `maxQp`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H265_RATE_CONTROL_LAYER_INFO_KHR`
*  `minQp` must be a valid `VkVideoEncodeH265QpKHR` structure
*  `maxQp` must be a valid `VkVideoEncodeH265QpKHR` structure
*  `maxFrameSize` must be a valid `VkVideoEncodeH265FrameSizeKHR` structure

### Structure Chaining
Extends the structure::
  * [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_h265, `VkBool32`, [VkStructureType](VkStructureType.md), `VkVideoEncodeH265FrameSizeKHR`, `VkVideoEncodeH265QpKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH265RateControlLayerInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md), [VkVideoEncodeRateControlLayerInfoKHR](VkVideoEncodeRateControlLayerInfoKHR.md), [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
