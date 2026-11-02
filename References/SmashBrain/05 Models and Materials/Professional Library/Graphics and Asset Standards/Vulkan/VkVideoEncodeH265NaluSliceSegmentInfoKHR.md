---
title: "VkVideoEncodeH265NaluSliceSegmentInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH265NaluSliceSegmentInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH265NaluSliceSegmentInfoKHR - Structure specifies H.265 encode slice segment NALU parameters

## C Specification

The `VkVideoEncodeH265NaluSliceSegmentInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeH265NaluSliceSegmentInfoKHR {
    VkStructureType                                sType;
    const void*                                    pNext;
    int32_t                                        constantQp;
    const StdVideoEncodeH265SliceSegmentHeader*    pStdSliceSegmentHeader;
} VkVideoEncodeH265NaluSliceSegmentInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `constantQp` is the QP to use for the slice segment if the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) configured for the video
    session is `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`.
  * `pStdSliceSegmentHeader` is a pointer to a
    `StdVideoEncodeH265SliceSegmentHeader` structure specifying
    [H.265 slice segment header
    parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-slice-segment-header-params) for the slice segment.

## Description

Std Slice Segment Header Parameters::

The members of the `StdVideoEncodeH265SliceSegmentHeader` structure
pointed to by `pStdSliceSegmentHeader` are interpreted as follows:

  * `flags`.reserved and `reserved1` are used only for padding
    purposes and are otherwise ignored;
  * if `pWeightTable` is not `NULL`, then it is a pointer to a
    `StdVideoEncodeH265WeightTable` that is interpreted as follows:
    * `flags`.luma_weight_l0_flag, `flags`.chroma_weight_l0_flag,
     `flags`.luma_weight_l1_flag, and `flags`.chroma_weight_l1_flag
     are bitmasks where bit index $i$ corresponds to
     `luma_weight_l0_flag[i]`, `chroma_weight_l0_flag[i]`,
     `luma_weight_l1_flag[i]`, and `chroma_weight_l1_flag[i]`, respectively,
     as defined in section 7.4.7.3 of the [ITU-T H.265
     Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
    * all other members of `StdVideoEncodeH265WeightTable` are interpreted
     as defined in section 7.4.7.3 of the [ITU-T H.265
     Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * all other members are interpreted as defined in section 7.4.7.1 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H265_NALU_SLICE_SEGMENT_INFO_KHR`
*  `pNext` must be `NULL`
*  `pStdSliceSegmentHeader` must be a valid pointer to a valid `StdVideoEncodeH265SliceSegmentHeader` value

## See Also

reflink:VK_KHR_video_encode_h265, [VkStructureType](VkStructureType.md), [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH265NaluSliceSegmentInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md).
