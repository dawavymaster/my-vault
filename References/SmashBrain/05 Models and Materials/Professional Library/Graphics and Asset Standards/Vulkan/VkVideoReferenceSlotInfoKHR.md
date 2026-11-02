---
title: "VkVideoReferenceSlotInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoReferenceSlotInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoReferenceSlotInfoKHR - Structure specifying information about a reference picture slot

## C Specification

The `VkVideoReferenceSlotInfoKHR` structure is defined as:

```c
typedef struct VkVideoReferenceSlotInfoKHR {
    VkStructureType                         sType;
    const void*                             pNext;
    int32_t                                 slotIndex;
    const VkVideoPictureResourceInfoKHR*    pPictureResource;
} VkVideoReferenceSlotInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `slotIndex` is the index of the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) or a negative
    integer value.
  * `pPictureResource` is `NULL` or a pointer to a
    [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md) structure describing the
    [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) associated with the
    DPB slot index specified by `slotIndex`.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_REFERENCE_SLOT_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkVideoDecodeAV1DpbSlotInfoKHR](VkVideoDecodeAV1DpbSlotInfoKHR.md), [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md), [VkVideoDecodeH265DpbSlotInfoKHR](VkVideoDecodeH265DpbSlotInfoKHR.md), [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md), [VkVideoEncodeH264DpbSlotInfoKHR](VkVideoEncodeH264DpbSlotInfoKHR.md), [VkVideoEncodeH265DpbSlotInfoKHR](VkVideoEncodeH265DpbSlotInfoKHR.md), or `VkVideoReferenceIntraRefreshInfoKHR`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `pPictureResource` is not `NULL`, `pPictureResource` must be a valid pointer to a valid [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md) structure

## See Also

reflink:VK_KHR_video_queue, [VkStructureType](VkStructureType.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoReferenceSlotInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md), [VkVideoDecodeAV1DpbSlotInfoKHR](VkVideoDecodeAV1DpbSlotInfoKHR.md), [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md), [VkVideoDecodeH265DpbSlotInfoKHR](VkVideoDecodeH265DpbSlotInfoKHR.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md), [VkVideoEncodeH264DpbSlotInfoKHR](VkVideoEncodeH264DpbSlotInfoKHR.md), [VkVideoEncodeH265DpbSlotInfoKHR](VkVideoEncodeH265DpbSlotInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md).
