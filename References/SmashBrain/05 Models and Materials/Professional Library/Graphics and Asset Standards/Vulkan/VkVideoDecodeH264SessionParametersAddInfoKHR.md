---
title: "VkVideoDecodeH264SessionParametersAddInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeH264SessionParametersAddInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeH264SessionParametersAddInfoKHR - Structure specifies H.264 decoder parameter set information

## C Specification

The `VkVideoDecodeH264SessionParametersAddInfoKHR` structure is defined
as:

```c
typedef struct VkVideoDecodeH264SessionParametersAddInfoKHR {
    VkStructureType                            sType;
    const void*                                pNext;
    uint32_t                                   stdSPSCount;
    const StdVideoH264SequenceParameterSet*    pStdSPSs;
    uint32_t                                   stdPPSCount;
    const StdVideoH264PictureParameterSet*     pStdPPSs;
} VkVideoDecodeH264SessionParametersAddInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stdSPSCount` is the number of elements in the `pStdSPSs` array.
  * `pStdSPSs` is a pointer to an array of
    `StdVideoH264SequenceParameterSet` structures describing the
    [H.264 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-sps) entries to add.
  * `stdPPSCount` is the number of elements in the `pStdPPSs` array.
  * `pStdPPSs` is a pointer to an array of
    `StdVideoH264PictureParameterSet` structures describing the
    [H.264 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-pps) entries to add.

## Description

This structure can be specified in the following places:

  * In the `pParametersAddInfo` member of the
    [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md) structure
    specified in the `pNext` chain of
    [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md) used to create a
    [video session parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-parameters) object.
    In this case, if the video codec operation the video session parameters
    object is created with is
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then it defines the
    set of initial parameters to add to the created object (see
    [Creating Video Session
    Parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#creating-video-session-parameters)).
  * In the `pNext` chain of `VkVideoSessionParametersUpdateInfoKHR`.
    In this case, if the video codec operation the
    [video session parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-parameters) object to be
    updated was created with is
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then it defines the
    set of parameters to add to it (see
    [Updating Video Session Parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-parameters-update)).

### Valid Usage
  * 
    The `seq_parameter_set_id` member of each
    `StdVideoH264SequenceParameterSet` structure specified in the
    elements of `pStdSPSs` must be unique within `pStdSPSs`
  * 
    The pair constructed from the `seq_parameter_set_id` and
    `pic_parameter_set_id` members of each
    `StdVideoH264PictureParameterSet` structure specified in the elements
    of `pStdPPSs` must be unique within `pStdPPSs`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_H264_SESSION_PARAMETERS_ADD_INFO_KHR`
*  If `stdSPSCount` is not `0`, `pStdSPSs` must be a valid pointer to an array of `stdSPSCount` `StdVideoH264SequenceParameterSet` values
*  If `stdPPSCount` is not `0`, `pStdPPSs` must be a valid pointer to an array of `stdPPSCount` `StdVideoH264PictureParameterSet` values

### Structure Chaining
Extends the structure::
  * `VkVideoSessionParametersUpdateInfoKHR`

## See Also

reflink:VK_KHR_video_decode_h264, [VkStructureType](VkStructureType.md), [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeH264SessionParametersAddInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md), [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md).
