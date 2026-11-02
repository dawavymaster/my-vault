---
title: "VkVideoDecodeH265InlineSessionParametersInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeH265InlineSessionParametersInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeH265InlineSessionParametersInfoKHR - Structure specifies inline H.265 decoder parameter set information

## C Specification

The `VkVideoDecodeH265InlineSessionParametersInfoKHR` structure is
defined as:

```c
typedef struct VkVideoDecodeH265InlineSessionParametersInfoKHR {
    VkStructureType                            sType;
    const void*                                pNext;
    const StdVideoH265VideoParameterSet*       pStdVPS;
    const StdVideoH265SequenceParameterSet*    pStdSPS;
    const StdVideoH265PictureParameterSet*     pStdPPS;
} VkVideoDecodeH265InlineSessionParametersInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdVPS` is `NULL` or a pointer to an instance of the
    `StdVideoH265VideoParameterSet` structure describing the
    [active H.265 VPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-active-vps).
  * `pStdSPS` is `NULL` or a pointer to an instance of the
    `StdVideoH265SequenceParameterSet` structure describing the
    [active H.265 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-active-sps).
  * `pStdPPS` is `NULL` or a pointer to an instance of the
    `StdVideoH265PictureParameterSet` structure describing the
    [active H.265 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-active-pps).

## Description

If `pStdVPS`, `pStdSPS`, or `pStdPPS` is not `NULL`, the issued
video decode operations will use the parameter sets specified by them,
respectively, instead of the corresponding active parameter sets being
sourced from the bound video session parameters object.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_H265_INLINE_SESSION_PARAMETERS_INFO_KHR`
*  If `pStdVPS` is not `NULL`, `pStdVPS` must be a valid pointer to a valid `StdVideoH265VideoParameterSet` value
*  If `pStdSPS` is not `NULL`, `pStdSPS` must be a valid pointer to a valid `StdVideoH265SequenceParameterSet` value
*  If `pStdPPS` is not `NULL`, `pStdPPS` must be a valid pointer to a valid `StdVideoH265PictureParameterSet` value

### Structure Chaining
Extends the structure::
  * [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_h265, reflink:VK_KHR_video_maintenance2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeH265InlineSessionParametersInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md).
