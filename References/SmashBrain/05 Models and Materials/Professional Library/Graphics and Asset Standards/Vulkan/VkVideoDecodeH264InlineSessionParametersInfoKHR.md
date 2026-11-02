---
title: "VkVideoDecodeH264InlineSessionParametersInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeH264InlineSessionParametersInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeH264InlineSessionParametersInfoKHR - Structure specifies inline H.264 decoder parameter set information

## C Specification

The `VkVideoDecodeH264InlineSessionParametersInfoKHR` structure is
defined as:

```c
typedef struct VkVideoDecodeH264InlineSessionParametersInfoKHR {
    VkStructureType                            sType;
    const void*                                pNext;
    const StdVideoH264SequenceParameterSet*    pStdSPS;
    const StdVideoH264PictureParameterSet*     pStdPPS;
} VkVideoDecodeH264InlineSessionParametersInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdSPS` is `NULL` or a pointer to an instance of the
    `StdVideoH264SequenceParameterSet` structure describing the
    [active H.264 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-active-sps).
  * `pStdPPS` is `NULL` or a pointer to an instance of the
    `StdVideoH264PictureParameterSet` structure describing the
    [active H.264 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-active-pps).

## Description

If `pStdSPS` or `pStdPPS` is not `NULL`, the issued video decode
operations will use the parameter sets specified by them, respectively,
instead of the corresponding parameter sets being sourced from the bound
video session parameters object.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_H264_INLINE_SESSION_PARAMETERS_INFO_KHR`
*  If `pStdSPS` is not `NULL`, `pStdSPS` must be a valid pointer to a valid `StdVideoH264SequenceParameterSet` value
*  If `pStdPPS` is not `NULL`, `pStdPPS` must be a valid pointer to a valid `StdVideoH264PictureParameterSet` value

### Structure Chaining
Extends the structure::
  * [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_h264, reflink:VK_KHR_video_maintenance2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeH264InlineSessionParametersInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md).
