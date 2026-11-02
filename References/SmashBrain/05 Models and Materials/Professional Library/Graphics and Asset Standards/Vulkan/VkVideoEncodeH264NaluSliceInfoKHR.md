---
title: "VkVideoEncodeH264NaluSliceInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH264NaluSliceInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH264NaluSliceInfoKHR - Structure specifies H.264 encode slice NALU parameters

## C Specification

The `VkVideoEncodeH264NaluSliceInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeH264NaluSliceInfoKHR {
    VkStructureType                         sType;
    const void*                             pNext;
    int32_t                                 constantQp;
    const StdVideoEncodeH264SliceHeader*    pStdSliceHeader;
} VkVideoEncodeH264NaluSliceInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `constantQp` is the QP to use for the slice if the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) configured for the video
    session is `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`.
  * `pStdSliceHeader` is a pointer to a
    `StdVideoEncodeH264SliceHeader` structure specifying
    [H.264 slice header parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-slice-header-params) for
    the slice.

## Description

Std Slice Header Parameters::

The members of the `StdVideoEncodeH264SliceHeader` structure pointed to
by `pStdSliceHeader` are interpreted as follows:

  * `flags`.reserved and `reserved1` are used only for padding
    purposes and are otherwise ignored;
  * if `pWeightTable` is not `NULL`, then it is a pointer to a
    `StdVideoEncodeH264WeightTable` that is interpreted as follows:
    * `flags`.reserved is used only for padding purposes and is otherwise
     ignored;
    * all other members of `StdVideoEncodeH264WeightTable` are interpreted
     as defined in section 7.4.3.2 of the [ITU-T H.264
     Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
  * all other members are interpreted as defined in section 7.4.3 of the
    [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H264_NALU_SLICE_INFO_KHR`
*  `pNext` must be `NULL`
*  `pStdSliceHeader` must be a valid pointer to a valid `StdVideoEncodeH264SliceHeader` value

## See Also

reflink:VK_KHR_video_encode_h264, [VkStructureType](VkStructureType.md), [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH264NaluSliceInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md).
