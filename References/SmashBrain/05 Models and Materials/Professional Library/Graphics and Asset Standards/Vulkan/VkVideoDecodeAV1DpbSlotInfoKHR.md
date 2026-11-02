---
title: "VkVideoDecodeAV1DpbSlotInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeAV1DpbSlotInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_decode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeAV1DpbSlotInfoKHR - Structure specifies AV1 DPB information when decoding a frame

## C Specification

The `VkVideoDecodeAV1DpbSlotInfoKHR` structure is defined as:

```c
typedef struct VkVideoDecodeAV1DpbSlotInfoKHR {
    VkStructureType                          sType;
    const void*                              pNext;
    const StdVideoDecodeAV1ReferenceInfo*    pStdReferenceInfo;
} VkVideoDecodeAV1DpbSlotInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdReferenceInfo` is a pointer to a
    `StdVideoDecodeAV1ReferenceInfo` structure specifying
    [AV1 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-reference-info).

## Description

This structure is specified in the `pNext` chain of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pSetupReferenceSlot`, if not `NULL`, and
the `pNext` chain of the elements of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots` to specify the
codec-specific reference picture information for an [AV1 decode
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1).

Active Reference Picture Information::

When this structure is specified in the `pNext` chain of the elements of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots`, one element is added to
the list of [active reference
pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-active-reference-picture-info) used by the video decode operation for each element of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots` as follows:

  * The image subregion used is determined according to the
    [AV1 Decode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-picture-data-access)
    section.
  * The reference picture is associated with the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index
    specified in the `slotIndex` member of the corresponding element of
    [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pReferenceSlots`.
  * The reference picture is associated with the
    [AV1 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-reference-info) provided in
    `pStdReferenceInfo`.

Reconstructed Picture Information::

When this structure is specified in the `pNext` chain of
[VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pSetupReferenceSlot`, the information
related to the [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-reconstructed-picture-info)
is defined as follows:

  * The image subregion used is determined according to the
    [AV1 Decode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-picture-data-access)
    section.
  * If [reference picture setup](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-ref-pic-setup) is requested,
    then the reconstructed picture is used to [activate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states)
    the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) with the index specified in
    [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)::`pSetupReferenceSlot`->slotIndex.
  * The reconstructed picture is associated with the
    [AV1 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-reference-info) provided in
    `pStdReferenceInfo`.

Std Reference Information::

The members of the `StdVideoDecodeAV1ReferenceInfo` structure pointed to
by `pStdReferenceInfo` are interpreted as follows:

  * `flags`.reserved and `reserved1` are used only for padding
    purposes and are otherwise ignored;
  * `flags`.disable_frame_end_update_cdf is interpreted as defined in
    section 6.8.2 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `flags`.segmentation_enabled is interpreted as defined in section
    6.8.13 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `frame_type` is interpreted as defined in section 6.8.2 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
**NOTE**
The `frame_type` member is defined with the type `uint8_t`, but it
takes the same values defined in the `StdVideoAV1FrameType` enumeration
type as `StdVideoDecodeAV1PictureInfo`::`frame_type`.
  * `RefFrameSignBias` is a bitmask where bit index $i$ corresponds
    to `RefFrameSignBias[i]` as defined in section 6.8.2 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `OrderHint` is interpreted as defined in section 6.8.2 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `SavedOrderHints` is interpreted as defined in section 7.20 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1).
**NOTE**
When the AV1 reference information is provided for the reconstructed
picture, certain parameters (e.g. `frame_type`) are specified both in the
[AV1 picture information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-picture-info) and in the AV1 reference
information.
This is necessary because unlike the AV1 picture information, which is only
used for the purposes of the video decode operation in question, the AV1
reference information specified for the reconstructed picture may be
associated with the activated DPB slot, meaning that some implementations
may maintain it as part of the [reference picture
metadata](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-metadata) corresponding to the video picture resource associated with the
DPB slot.
When the AV1 reference information is provided for an active reference
picture, the specified parameters correspond to the parameters specified
when the DPB slot was activated (set up) with the reference picture, as
usual, in order to communicate these parameters for implementations that do
not maintain any subset of these parameters as part of the DPB slot's
[reference picture metadata](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-metadata).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_AV1_DPB_SLOT_INFO_KHR`
*  `pStdReferenceInfo` must be a valid pointer to a valid `StdVideoDecodeAV1ReferenceInfo` value

### Structure Chaining
Extends the structure::
  * [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md)

## See Also

reflink:VK_KHR_video_decode_av1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeAV1DpbSlotInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md).
