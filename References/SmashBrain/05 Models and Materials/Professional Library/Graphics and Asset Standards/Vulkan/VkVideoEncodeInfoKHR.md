---
title: "VkVideoEncodeInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeInfoKHR - Structure specifying video encode parameters

## C Specification

The `VkVideoEncodeInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeInfoKHR {
    VkStructureType                       sType;
    const void*                           pNext;
    VkVideoEncodeFlagsKHR                 flags;
    VkBuffer                              dstBuffer;
    VkDeviceSize                          dstBufferOffset;
    VkDeviceSize                          dstBufferRange;
    VkVideoPictureResourceInfoKHR         srcPictureResource;
    const VkVideoReferenceSlotInfoKHR*    pSetupReferenceSlot;
    uint32_t                              referenceSlotCount;
    const VkVideoReferenceSlotInfoKHR*    pReferenceSlots;
    uint32_t                              precedingExternallyEncodedBytes;
} VkVideoEncodeInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is a pointer to a structure extending this structure.
  * `flags` is a bitmask of `VkVideoEncodeFlagBitsKHR` indicating
    video encode command flags.
  * `dstBuffer` is the destination video bitstream buffer to write the
    encoded bitstream to.
  * `dstBufferOffset` is the starting offset in bytes from the start of
    `dstBuffer` to write the encoded bitstream to.
  * `dstBufferRange` is the maximum bitstream size in bytes that can be
    written to `dstBuffer`, starting from `dstBufferOffset`.
  * `srcPictureResource` is the video picture resource to use as the
    [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture).
  * `pSetupReferenceSlot` is `NULL` or a pointer to a
    [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure specifying the
    [reconstructed picture information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-reconstructed-picture-info).
  * `referenceSlotCount` is the number of elements in the
    `pReferenceSlots` array.
  * `pReferenceSlots` is `NULL` or a pointer to an array of
    [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures describing the DPB slots
    and corresponding [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) resources to
    use in this video encode operation (the set of
    [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures)).
  * `precedingExternallyEncodedBytes` is the number of bytes externally
    encoded by the application to the video bitstream and is used to update
    the internal state of the implementation's [rate
    control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control) algorithm to account for the bitrate budget consumed by these
    externally encoded bytes.

## Description

### Valid Usage
  * 
    `dstBuffer` must have been created with the
    `VK_BUFFER_USAGE_VIDEO_ENCODE_DST_BIT_KHR` usage flag set
  * 
    `dstBufferOffset` must be less than the size of `dstBuffer`
  * 
    `dstBufferRange` must be less than or equal to the size of
    `dstBuffer` minus `dstBufferOffset`
  * 
    If `pSetupReferenceSlot` is not `NULL`, then its `slotIndex`
    member must not be negative
  * 
    If `pSetupReferenceSlot` is not `NULL`, then its
    `pPictureResource` must not be `NULL`
  * 
    The `slotIndex` member of each element of `pReferenceSlots`
    must not be negative
  * 
    The `pPictureResource` member of each element of
    `pReferenceSlots` must not be `NULL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md), [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md), [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md), `VkVideoEncodeIntraRefreshInfoKHR`, [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md), or [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkVideoEncodeFlagBitsKHR` values
*  `dstBuffer` must be a valid `VkBuffer` handle
*  `srcPictureResource` must be a valid [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md) structure
*  If `pSetupReferenceSlot` is not `NULL`, `pSetupReferenceSlot` must be a valid pointer to a valid [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure
*  If `referenceSlotCount` is not `0`, `pReferenceSlots` must be a valid pointer to an array of `referenceSlotCount` valid [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures

## See Also

reflink:VK_KHR_video_encode_queue, `VkBuffer`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeFlagsKHR, [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md), [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md), [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md), [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md), [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md), [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md).
