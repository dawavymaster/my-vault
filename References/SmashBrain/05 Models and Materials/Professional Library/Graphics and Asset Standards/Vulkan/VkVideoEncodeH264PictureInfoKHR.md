---
title: "VkVideoEncodeH264PictureInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH264PictureInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h264_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH264PictureInfoKHR - Structure specifies H.264 encode frame parameters

## C Specification

The `VkVideoEncodeH264PictureInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeH264PictureInfoKHR {
    VkStructureType                             sType;
    const void*                                 pNext;
    uint32_t                                    naluSliceEntryCount;
    const VkVideoEncodeH264NaluSliceInfoKHR*    pNaluSliceEntries;
    const StdVideoEncodeH264PictureInfo*        pStdPictureInfo;
    VkBool32                                    generatePrefixNalu;
} VkVideoEncodeH264PictureInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `naluSliceEntryCount` is the number of elements in
    `pNaluSliceEntries`.
  * `pNaluSliceEntries` is a pointer to an array of
    `naluSliceEntryCount` [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md)
    structures specifying the parameters of the individual H.264 slices to
    encode for the input picture.
  * `pStdPictureInfo` is a pointer to a
    `StdVideoEncodeH264PictureInfo` structure specifying
    [H.264 picture information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-picture-info).
  * `generatePrefixNalu` controls whether prefix NALUs are generated
    before slice NALUs into the target bitstream, as defined in sections
    7.3.2.12 and 7.4.2.12 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264).

## Description

This structure is specified in the `pNext` chain of the
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md) structure passed to [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md) to
specify the codec-specific picture information for an [H.264
encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264).

Encode Input Picture Information::

When this structure is specified in the `pNext` chain of the
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md) structure passed to [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md),
the information related to the [encode input
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture-info) is defined as follows:

  * The image subregion used is determined according to the
    [H.264 Encode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-picture-data-access)
    section.
  * The encode input picture is associated with the
    [H.264 picture information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-picture-info) provided in
    `pStdPictureInfo`.

Std Picture Information::

The members of the `StdVideoEncodeH264PictureInfo` structure pointed to
by `pStdPictureInfo` are interpreted as follows:

  * `flags`.reserved and `reserved1` are used only for padding
    purposes and are otherwise ignored;
  * `flags`.IdrPicFlag as defined in section 7.4.1 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
  * `flags`.is_reference as defined in section 3.136 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
  * `seq_parameter_set_id` and `pic_parameter_set_id` are used to
    identify the active parameter sets, as described below;
  * `primary_pic_type` as defined in section 7.4.2 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
  * `PicOrderCnt` as defined in section 8.2 of the [ITU-T
    H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
  * `temporal_id` as defined in section G.7.4.1.1 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
  * if `pRefLists` is not `NULL`, then it is a pointer to a
    `StdVideoEncodeH264ReferenceListsInfo` structure that is interpreted
    as follows:
    * `flags`.reserved is used only for padding purposes and is otherwise
     ignored;
    * `ref_pic_list_modification_flag_l0` and
     `ref_pic_list_modification_flag_l1` as defined in section 7.4.3.1 of
     the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
    * `num_ref_idx_l0_active_minus1` and `num_ref_idx_l1_active_minus1`
     as defined in section 7.4.3 of the [ITU-T H.264
     Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
    * `RefPicList0` and `RefPicList1` as defined in section 8.2.4 of
     the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264) where each element of
     these arrays either identifies an
     [active reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-active-reference-picture-info) using
     its [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index or contains the value
     `STD_VIDEO_H264_NO_REFERENCE_PICTURE` to indicate "`no reference
     picture`";
    * if `refList0ModOpCount` is not zero, then
     `pRefList0ModOperations` is a pointer to an array of
     `refList0ModOpCount` number of
     `StdVideoEncodeH264RefListModEntry` structures specifying the
     modification parameters for the reference list L0 as defined in section
     7.4.3.1 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
    * if `refList1ModOpCount` is not zero, then
     `pRefList1ModOperations` is a pointer to an array of
     `refList1ModOpCount` number of
     `StdVideoEncodeH264RefListModEntry` structures specifying the
     modification parameters for the reference list L1 as defined in section
     7.4.3.1 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
    * if `refPicMarkingOpCount` is not zero, then
     `pRefPicMarkingOperations` is a pointer to an array of
     `refPicMarkingOpCount` number of
     `StdVideoEncodeH264RefPicMarkingEntry` structures specifying the
     reference picture marking parameters as defined in section 7.4.3.3 of
     the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264);
  * all other members are interpreted as defined in section 7.4.3 of the
    [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264).

Reference picture setup is controlled by the value of
`StdVideoEncodeH264PictureInfo`::`flags`.is_reference.
If it is set and a [reconstructed
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-reconstructed-picture-info) is specified, then the latter is used as the target of picture
reconstruction to [activate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot)
specified in `pEncodeInfo`->pSetupReferenceSlot->slotIndex.
If `StdVideoEncodeH264PictureInfo`::`flags`.is_reference is not set,
but a [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-reconstructed-picture-info) is
specified, then the corresponding picture reference associated with the
[DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) is invalidated, as described in the
[DPB Slot States](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) section.

Active Parameter Sets::

The members of the `StdVideoEncodeH264PictureInfo` structure pointed to
by `pStdPictureInfo` are used to select the active parameter sets to use
from the bound video session parameters object, as follows:

  *  The _active SPS_ is the
    [SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-sps) identified by the key specified in
    `StdVideoEncodeH264PictureInfo`::`seq_parameter_set_id`.
  *  The _active PPS_ is the
    [PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-pps) identified by the key specified by the pair
    constructed from
    `StdVideoEncodeH264PictureInfo`::`seq_parameter_set_id` and
    `StdVideoEncodeH264PictureInfo`::`pic_parameter_set_id`.

H.264 encoding uses _explicit weighted sample prediction_ for a slice, as
defined in section 8.4.2.3 of the [ITU-T H.264 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h264),
if any of the following conditions are true for the active
[PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-pps) and the `pStdSliceHeader` member of the
corresponding element of `pNaluSliceEntries`:

  * `pStdSliceHeader`->slice_type is `STD_VIDEO_H264_SLICE_TYPE_P`
    and `weighted_pred_flag` is enabled in the active PPS.
  * `pStdSliceHeader`->slice_type is `STD_VIDEO_H264_SLICE_TYPE_B`
    and `weighted_bipred_idc` in the active PPS equals
    `STD_VIDEO_H264_WEIGHTED_BIPRED_IDC_EXPLICIT`.

### Valid Usage
  * 
    `naluSliceEntryCount` must be between `1` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`maxSliceCount`, inclusive,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    used video profile
  * 
    If [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_GENERATE_PREFIX_NALU_BIT_KHR`, then
    `generatePrefixNalu` must be `VK_FALSE`
  * 
    If [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_PREDICTION_WEIGHT_TABLE_GENERATED_BIT_KHR`
    and the slice corresponding to any element of `pNaluSliceEntries`
    uses [explicit weighted sample prediction](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-weighted-pred),
    then
    [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md)::`pStdSliceHeader`->pWeightTable
    must not be `NULL` for that element of `pNaluSliceEntries`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H264_PICTURE_INFO_KHR`
*  `pNaluSliceEntries` must be a valid pointer to an array of `naluSliceEntryCount` valid [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md) structures
*  `pStdPictureInfo` must be a valid pointer to a valid `StdVideoEncodeH264PictureInfo` value
*  `naluSliceEntryCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_h264, `VkBool32`, [VkStructureType](VkStructureType.md), [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH264PictureInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
