---
title: "VkVideoDecodeH265DpbSlotInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeH265DpbSlotInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/h265_decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeH265DpbSlotInfoKHR - Structure specifies H.265 DPB information when decoding a frame

## C Specification

The `VkVideoDecodeH265DpbSlotInfoKHR` structure is defined as:

```c
typedef struct VkVideoDecodeH265DpbSlotInfoKHR {
    VkStructureType                           sType;
    const void*                               pNext;
    const StdVideoDecodeH265ReferenceInfo*    pStdReferenceInfo;
} VkVideoDecodeH265DpbSlotInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdReferenceInfo` is a pointer to a
    `StdVideoDecodeH265ReferenceInfo` structure specifying reference
    picture information described in section 8.3 of the [ITU-T
    H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265).

## Description

This structure is specified in the `pNext` chain of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pSetupReferenceSlot`, if not `NULL`, and
the `pNext` chain of the elements of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots` to specify the
codec-specific reference picture information for an [H.265
decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265).

Active Reference Picture Information::

When this structure is specified in the `pNext` chain of the elements of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots`, one element is added to
the list of [active reference
pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-active-reference-picture-info) used by the video decode operation for each element of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots` as follows:

  * The image subregion used is determined according to the
    [H.265 Decode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-picture-data-access)
    section.
  * The reference picture is associated with the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index
    specified in the `slotIndex` member of the corresponding element of
    [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots`.
  * The reference picture is associated with the
    [H.265 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-reference-info) provided in
    `pStdReferenceInfo`.

Reconstructed Picture Information::

When this structure is specified in the `pNext` chain of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pSetupReferenceSlot`, the information
related to the [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-reconstructed-picture-info)
is defined as follows:

  * The image subregion used is determined according to the
    [H.265 Decode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-picture-data-access)
    section.
  * If [reference picture setup](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-ref-pic-setup) is requested,
    then the reconstructed picture is used to [activate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states)
    the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) with the index specified in
    [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pSetupReferenceSlot`->slotIndex.
  * The reconstructed picture is associated with the
    [H.265 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-reference-info) provided in
    `pStdReferenceInfo`.

Std Reference Information::

The members of the `StdVideoDecodeH265ReferenceInfo` structure pointed to
by `pStdReferenceInfo` are interpreted as follows:

  * `flags`.used_for_long_term_reference is used to indicate whether the
    picture is marked as "`used for long-term reference`" as defined in
    section 8.3.2 of the [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * `flags`.unused_for_reference is used to indicate whether the picture
    is marked as "`unused for reference`" as defined in section 8.3.2 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265);
  * all other members are interpreted as defined in section 8.3 of the
    [ITU-T H.265 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#itu-t-h265).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_H265_DPB_SLOT_INFO_KHR`
*  `pStdReferenceInfo` must be a valid pointer to a valid `StdVideoDecodeH265ReferenceInfo` value

### Structure Chaining
Extends the structure::
  * [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_h265, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeH265DpbSlotInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md).
