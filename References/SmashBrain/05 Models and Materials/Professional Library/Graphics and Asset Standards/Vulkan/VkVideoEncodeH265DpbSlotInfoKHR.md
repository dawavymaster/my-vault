---
title: "VkVideoEncodeH265DpbSlotInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH265DpbSlotInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH265DpbSlotInfoKHR - Structure specifies H.265 encode DPB picture information

## C Specification

The `VkVideoEncodeH265DpbSlotInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeH265DpbSlotInfoKHR {
    VkStructureType                           sType;
    const void*                               pNext;
    const StdVideoEncodeH265ReferenceInfo*    pStdReferenceInfo;
} VkVideoEncodeH265DpbSlotInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdReferenceInfo` is a pointer to a
    `StdVideoEncodeH265ReferenceInfo` structure specifying
    [H.265 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-reference-info).

## Description

This structure is specified in the `pNext` chain of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pSetupReferenceSlot`, if not `NULL`, and
the `pNext` chain of the elements of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots` to specify the
codec-specific reference picture information for an [H.265
encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265).

Active Reference Picture Information::

When this structure is specified in the `pNext` chain of the elements of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots`, one element is added to
the list of [active reference
pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-active-reference-picture-info) used by the video encode operation for each element of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots` as follows:

  * The image subregion used is determined according to the
    [H.265 Encode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-picture-data-access)
    section.
  * The reference picture is associated with the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index
    specified in the `slotIndex` member of the corresponding element of
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots`.
  * The reference picture is associated with the
    [H.265 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-reference-info) provided in
    `pStdReferenceInfo`.

Reconstructed Picture Information::

When this structure is specified in the `pNext` chain of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pSetupReferenceSlot`, the information
related to the [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-reconstructed-picture-info)
is defined as follows:

  * The image subregion used is determined according to the
    [H.265 Encode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-picture-data-access)
    section.
  * If [reference picture setup](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-ref-pic-setup) is requested,
    then the reconstructed picture is used to [activate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states)
    the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) with the index specified in
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pSetupReferenceSlot`->slotIndex.
  * The reconstructed picture is associated with the
    [H.265 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-reference-info) provided in
    `pStdReferenceInfo`.

Std Reference Information::

The members of the `StdVideoEncodeH265ReferenceInfo` structure pointed to
by `pStdReferenceInfo` are interpreted as follows:

  * `flags`.reserved is used only for padding purposes and is otherwise
    ignored;
  * `flags`.used_for_long_term_reference is used to indicate whether the
    picture is marked as "`used for long-term reference`" as defined in
    section 8.3.2 of the [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `flags`.unused_for_reference is used to indicate whether the picture
    is marked as "`unused for reference`" as defined in section 8.3.2 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `pic_type` as defined in section 7.4.3.5 of the [ITU-T
    H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `PicOrderCntVal` as defined in section 8.3.1 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `TemporalId` as defined in section 7.4.2.2 of the [ITU-T
    H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H265_DPB_SLOT_INFO_KHR`
*  `pStdReferenceInfo` must be a valid pointer to a valid `StdVideoEncodeH265ReferenceInfo` value

### Structure Chaining
Extends the structure::
  * [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_h265, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH265DpbSlotInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md).
