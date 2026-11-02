---
title: "VkVideoDecodeH265PictureInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeH265PictureInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeH265PictureInfoKHR - Structure specifies H.265 picture information when decoding a frame

## C Specification

The `VkVideoDecodeH265PictureInfoKHR` structure is defined as:

```c
typedef struct VkVideoDecodeH265PictureInfoKHR {
    VkStructureType                         sType;
    const void*                             pNext;
    const StdVideoDecodeH265PictureInfo*    pStdPictureInfo;
    uint32_t                                sliceSegmentCount;
    const uint32_t*                         pSliceSegmentOffsets;
} VkVideoDecodeH265PictureInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdPictureInfo` is a pointer to a
    `StdVideoDecodeH265PictureInfo` structure specifying
    [H.265 picture information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-picture-info).
  * `sliceSegmentCount` is the number of elements in
    `pSliceSegmentOffsets`.
  * `pSliceSegmentOffsets` is a pointer to an array of
    `sliceSegmentCount` offsets specifying the start offset of the slice
    segments of the picture within the video bitstream buffer range
    specified in [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md).

## Description

This structure is specified in the `pNext` chain of the
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md) structure passed to [vkCmdDecodeVideoKHR](vkCmdDecodeVideoKHR.md) to
specify the codec-specific picture information for an [H.265
decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265).

Decode Output Picture Information::

When this structure is specified in the `pNext` chain of the
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md) structure passed to [vkCmdDecodeVideoKHR](vkCmdDecodeVideoKHR.md),
the information related to the [decode output
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture-info) is defined as follows:

  * The image subregion used is determined according to the
    [H.265 Decode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-picture-data-access)
    section.
  * The decode output picture is associated with the
    [H.265 picture information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-picture-info) provided in
    `pStdPictureInfo`.

Std Picture Information::

The members of the `StdVideoDecodeH265PictureInfo` structure pointed to
by `pStdPictureInfo` are interpreted as follows:

  * `reserved` is used only for padding purposes and is otherwise
    ignored;
  * `flags`.IrapPicFlag as defined in section 3.73 of the [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `flags`.IdrPicFlag as defined in section 3.67 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `flags`.IsReference as defined in section 3.132 of the [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, and
    `pps_pic_parameter_set_id` are used to identify the active parameter
    sets, as described below;
  * `PicOrderCntVal` as defined in section 8.3.1 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `NumBitsForSTRefPicSetInSlice` is the number of bits used in
    `st_ref_pic_set` when `short_term_ref_pic_set_sps_flag` is `0`, or `0`
    otherwise, as defined in sections 7.4.7 and 7.4.8 of the [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `NumDeltaPocsOfRefRpsIdx` is the value of `NumDeltaPocs[RefRpsIdx]`
    when `short_term_ref_pic_set_sps_flag` is `1`, or `0` otherwise, as
    defined in sections 7.4.7 and 7.4.8 of the [ITU-T H.265
    Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `RefPicSetStCurrBefore`, `RefPicSetStCurrAfter`, and
    `RefPicSetLtCurr` are interpreted as defined in section 8.3.2 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265) where each element of these
    arrays either identifies an
    [active reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-active-reference-picture-info) using
    its [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index or contains the value
    `STD_VIDEO_H265_NO_REFERENCE_PICTURE` to indicate "`no reference
    picture`";
  * all other members are interpreted as defined in section 8.3.2 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265).

Reference picture setup is controlled by the value of
`StdVideoDecodeH265PictureInfo`::`flags`.IsReference.
If it is set and a [reconstructed
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-reconstructed-picture-info) is specified, then the latter is used as the target of picture
reconstruction to [activate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) the corresponding
[DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot).
If `StdVideoDecodeH265PictureInfo`::`flags`.IsReference is not set,
but a [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-reconstructed-picture-info) is
specified, then the corresponding picture reference associated with the
[DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) is invalidated, as described in the
[DPB Slot States](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) section.

Active Parameter Sets::

The members of the `StdVideoDecodeH265PictureInfo` structure pointed to
by `pStdPictureInfo` are used to select the active parameter sets to use
from the specified [inline parameter
sets](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-inline-parameter-sets) or
from the bound video session parameters object, as follows:

  *  The _active VPS_ is the
    [VPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-vps) identified by the key specified in
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id`.
  *  The _active SPS_ is the
    [SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-sps) identified by the key specified by the pair
    constructed from
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id` and
    `StdVideoDecodeH265PictureInfo`::`pps_seq_parameter_set_id`.
  *  The _active PPS_ is the
    [PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-pps) identified by the key specified by the triplet
    constructed from
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id`,
    `StdVideoDecodeH265PictureInfo`::`pps_seq_parameter_set_id`, and
    `StdVideoDecodeH265PictureInfo`::`pps_pic_parameter_set_id`.

If the bound video session was created with
`VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR` and any of
the active parameter sets are specified
[inline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-inline-parameter-sets), then the corresponding inline
parameter set is used.
Otherwise, the parameter set in question is sourced from the bound video
session parameters object.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_H265_PICTURE_INFO_KHR`
*  `pStdPictureInfo` must be a valid pointer to a valid `StdVideoDecodeH265PictureInfo` value
*  `pSliceSegmentOffsets` must be a valid pointer to an array of `sliceSegmentCount` `uint32_t` values
*  `sliceSegmentCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_h265, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeH265PictureInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [vkCmdDecodeVideoKHR](vkCmdDecodeVideoKHR.md).
