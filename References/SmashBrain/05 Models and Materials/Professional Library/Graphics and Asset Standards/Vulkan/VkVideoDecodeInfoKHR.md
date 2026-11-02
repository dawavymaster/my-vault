---
title: "VkVideoDecodeInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/decode.adoc"
license: "CC-BY-4.0"
---

# VkVideoDecodeInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoDecodeInfoKHR - Structure specifying video decode parameters

## C Specification

The `VkVideoDecodeInfoKHR` structure is defined as:

```c
typedef struct VkVideoDecodeInfoKHR {
    VkStructureType                       sType;
    const void*                           pNext;
    VkVideoDecodeFlagsKHR                 flags;
    VkBuffer                              srcBuffer;
    VkDeviceSize                          srcBufferOffset;
    VkDeviceSize                          srcBufferRange;
    VkVideoPictureResourceInfoKHR         dstPictureResource;
    const VkVideoReferenceSlotInfoKHR*    pSetupReferenceSlot;
    uint32_t                              referenceSlotCount;
    const VkVideoReferenceSlotInfoKHR*    pReferenceSlots;
} VkVideoDecodeInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `srcBuffer` is the source video bitstream buffer to read the encoded
    bitstream from.
  * `srcBufferOffset` is the starting offset in bytes from the start of
    `srcBuffer` to read the encoded bitstream from.
  * `srcBufferRange` is the size in bytes of the encoded bitstream to
    decode from `srcBuffer`, starting from `srcBufferOffset`.
  * `dstPictureResource` is the video picture resource to use as the
    [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture).
  * `pSetupReferenceSlot` is `NULL` or a pointer to a
    [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure specifying the
    [reconstructed picture information](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-reconstructed-picture-info).
  * `referenceSlotCount` is the number of elements in the
    `pReferenceSlots` array.
  * `pReferenceSlots` is `NULL` or a pointer to an array of
    [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures describing the DPB slots
    and corresponding [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) resources to
    use in this video decode operation (the set of
    [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures)).

## Description

### Valid Usage
  * 
    `srcBuffer` must have been created with the
    `VK_BUFFER_USAGE_VIDEO_DECODE_SRC_BIT_KHR` usage flag set
  * 
    `srcBufferOffset` must be less than the size of `srcBuffer`
  * 
    `srcBufferRange` must be less than or equal to the size of
    `srcBuffer` minus `srcBufferOffset`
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
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_DECODE_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkVideoDecodeAV1InlineSessionParametersInfoKHR](VkVideoDecodeAV1InlineSessionParametersInfoKHR.md), [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md), [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md), [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md), [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md), [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md), [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md), or [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`
*  `srcBuffer` must be a valid `VkBuffer` handle
*  `dstPictureResource` must be a valid [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md) structure
*  If `pSetupReferenceSlot` is not `NULL`, `pSetupReferenceSlot` must be a valid pointer to a valid [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure
*  If `referenceSlotCount` is not `0`, `pReferenceSlots` must be a valid pointer to an array of `referenceSlotCount` valid [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures

## See Also

reflink:VK_KHR_video_decode_queue, `VkBuffer`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), tlink:VkVideoDecodeFlagsKHR, [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [vkCmdDecodeVideoKHR](vkCmdDecodeVideoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoDecodeInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeAV1InlineSessionParametersInfoKHR](VkVideoDecodeAV1InlineSessionParametersInfoKHR.md), [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md), [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md), [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md), [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md), [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md), [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md), [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md), [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [vkCmdDecodeVideoKHR](vkCmdDecodeVideoKHR.md).
