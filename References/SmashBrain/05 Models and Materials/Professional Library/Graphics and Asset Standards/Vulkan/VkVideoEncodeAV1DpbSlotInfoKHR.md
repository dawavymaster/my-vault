---
title: "VkVideoEncodeAV1DpbSlotInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeAV1DpbSlotInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/av1_encode.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeAV1DpbSlotInfoKHR - Structure specifies AV1 encode DPB picture information

## C Specification

The `VkVideoEncodeAV1DpbSlotInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeAV1DpbSlotInfoKHR {
    VkStructureType                          sType;
    const void*                              pNext;
    const StdVideoEncodeAV1ReferenceInfo*    pStdReferenceInfo;
} VkVideoEncodeAV1DpbSlotInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pStdReferenceInfo` is a pointer to a
    `StdVideoEncodeAV1ReferenceInfo` structure specifying
    [AV1 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-info).

## Description

This structure is specified in the `pNext` chain of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pSetupReferenceSlot`, if not `NULL`, and
the `pNext` chain of the elements of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots` to specify the
codec-specific reference picture information for an [AV1 encode
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1).

Active Reference Picture Information::

When this structure is specified in the `pNext` chain of the elements of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots`, one element is added to
the list of [active reference
pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-active-reference-picture-info) used by the video encode operation for each element of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots` as follows:

  * The image subregion used is determined according to the
    [AV1 Encode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-picture-data-access)
    section.
  * The reference picture is associated with the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index
    specified in the `slotIndex` member of the corresponding element of
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pReferenceSlots`.
  * The reference picture is associated with the
    [AV1 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-info) provided in
    `pStdReferenceInfo`.

Reconstructed Picture Information::

When this structure is specified in the `pNext` chain of
[VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pSetupReferenceSlot`, the information
related to the [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-reconstructed-picture-info)
is defined as follows:

  * The image subregion used is determined according to the
    [AV1 Encode Picture Data Access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-picture-data-access)
    section.
  * If [reference picture setup](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-ref-pic-setup) is requested,
    then the reconstructed picture is used to [activate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states)
    the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) with the index specified in
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`pSetupReferenceSlot`->slotIndex.
  * The reconstructed picture is associated with the
    [AV1 reference information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-reference-info) provided in
    `pStdReferenceInfo`.

Std Reference Information::

The members of the `StdVideoEncodeAV1ReferenceInfo` structure pointed to
by `pStdReferenceInfo` are interpreted as follows:

  * `flags`.reserved and `reserved1` are used only for padding
    purposes and are otherwise ignored;
  * `flags`.disable_frame_end_update_cdf is interpreted as defined in
    section 6.8.2 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `flags`.segmentation_enabled is interpreted as defined in section
    6.8.13 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `RefFrameId` is interpreted as the element of the `RefFrameId`
    array defined in section 6.8.2 of the [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1)
    corresponding to the reference frame;
  * `frame_type` is interpreted as defined in section 6.8.2 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `OrderHint` is interpreted as defined in section 6.8.2 of the
    [AV1 Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#aomedia-av1);
  * `pExtensionHeader` is `NULL` or a pointer to a
    `StdVideoEncodeAV1ExtensionHeader` structure whose `temporal_id`
    and `spatial_id` members specify the temporal and spatial layer ID of
    the reference frame, respectively.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_AV1_DPB_SLOT_INFO_KHR`
*  `pStdReferenceInfo` must be a valid pointer to a valid `StdVideoEncodeAV1ReferenceInfo` value

### Structure Chaining
Extends the structure::
  * [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_av1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeAV1DpbSlotInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md).
