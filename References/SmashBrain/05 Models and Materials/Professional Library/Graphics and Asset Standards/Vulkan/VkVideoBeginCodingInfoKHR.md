---
title: "VkVideoBeginCodingInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoBeginCodingInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoBeginCodingInfoKHR - Structure specifying video coding scope begin information

## C Specification

The `VkVideoBeginCodingInfoKHR` structure is defined as:

```c
typedef struct VkVideoBeginCodingInfoKHR {
    VkStructureType                       sType;
    const void*                           pNext;
    VkVideoBeginCodingFlagsKHR            flags;
    VkVideoSessionKHR                     videoSession;
    VkVideoSessionParametersKHR           videoSessionParameters;
    uint32_t                              referenceSlotCount;
    const VkVideoReferenceSlotInfoKHR*    pReferenceSlots;
} VkVideoBeginCodingInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `videoSession` is the video session object to be bound for the
    processing of the video commands.
  * `videoSessionParameters` is `VK_NULL_HANDLE` or a handle of a
    `VkVideoSessionParametersKHR` object to be used for the processing
    of the video commands.
    If `VK_NULL_HANDLE`, then no video session parameters object is
    bound for the duration of the video coding scope.
  * `referenceSlotCount` is the number of elements in the
    `pReferenceSlots` array.
  * `pReferenceSlots` is a pointer to an array of
    [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures specifying the information
    used to determine the set of [bound
    reference picture resources](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#bound-reference-picture-resources) for the video coding scope and their
    initial association with [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) indices.

## Description

Limiting values are defined below that are referenced by the relevant valid
usage statements of this structure.

  * Let `VkOffset2D codedOffsetGranularity` be the minimum alignment
    requirement for the coded offset of video picture resources.
    Unless otherwise defined, the value of the `x` and `y` members
    of `codedOffsetGranularity` are `0`.
    * If `videoSession` was created with an [H.264
     decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile) with a
     [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md)::`pictureLayout` of
     `VK_VIDEO_DECODE_H264_PICTURE_LAYOUT_INTERLACED_SEPARATE_PLANES_BIT_KHR`,
     then `codedOffsetGranularity` is equal to
     [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md)::`fieldOffsetGranularity`,
     as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for that
     video profile.

### Valid Usage
  * 
    `videoSession` must have memory bound to all of its memory bindings
    returned by [vkGetVideoSessionMemoryRequirementsKHR](vkGetVideoSessionMemoryRequirementsKHR.md) for
    `videoSession`
  * 
    Each non-negative [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md)::`slotIndex`
    specified in the elements of `pReferenceSlots` must be less than
    the [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` specified when
    `videoSession` was created
  * 
    Each video picture resource corresponding to any non-`NULL`
    `pPictureResource` member specified in the elements of
    `pReferenceSlots` must be [unique](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-uniqueness) within `pReferenceSlots`
  * 
    If the `pPictureResource` member of any element of
    `pReferenceSlots` is not `NULL`, then the image view specified in
    `pPictureResource`->imageViewBinding for that element must be
    [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-compatibility) with the video profile
    `videoSession` was created with
  * 
    If the `pPictureResource` member of any element of
    `pReferenceSlots` is not `NULL`, then the format of the image view
    specified in `pPictureResource`->imageViewBinding for that element
    must match the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`referencePictureFormat`
    `videoSession` was created with
  * 
    If the `pPictureResource` member of any element of
    `pReferenceSlots` is not `NULL`, then its `codedOffset` member
    must be an integer multiple of `codedOffsetGranularity`
  * 
    If the `pPictureResource` member of any element of
    `pReferenceSlots` is not `NULL`, then its `codedExtent` member
    must be between `minCodedExtent` and `maxCodedExtent`,
    inclusive, `videoSession` was created with
  * 
    If [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_CAPABILITY_SEPARATE_REFERENCE_IMAGES_BIT_KHR`, as returned
    by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    `videoSession` was created with, then
    `pPictureResource`->imageViewBinding of all elements of
    `pReferenceSlots` with a non-`NULL` `pPictureResource` member
    must specify image views created from the same image
  * 
    If `videoSession` was created with a decode operation and the
    `slotIndex` member of any element of `pReferenceSlots` is not
    negative, then the image view specified in
    `pPictureResource`->imageViewBinding for that element must have
    been created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`
    usage flag set
  * 
    If `videoSession` was created with an encode operation and the
    `slotIndex` member of any element of `pReferenceSlots` is not
    negative, then the image view specified in
    `pPictureResource`->imageViewBinding for that element must have
    been created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`
    usage flag set
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then
    `videoSessionParameters` must not be `VK_NULL_HANDLE`
    , unless the [`videoMaintenance2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoMaintenance2)
    feature is enabled
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then
    `videoSessionParameters` must not be `VK_NULL_HANDLE`
    , unless the [`videoMaintenance2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoMaintenance2)
    feature is enabled
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then
    `videoSessionParameters` must not be `VK_NULL_HANDLE`
    , unless the [`videoMaintenance2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoMaintenance2)
    feature is enabled
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then
    `videoSessionParameters` must not be `VK_NULL_HANDLE`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then
    `videoSessionParameters` must not be `VK_NULL_HANDLE`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then
    `videoSessionParameters` must not be `VK_NULL_HANDLE`
  * 
    If `videoSessionParameters` is not `VK_NULL_HANDLE`, it must
    have been created with `videoSession` specified in
    [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md)::`videoSession`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_BEGIN_CODING_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkVideoEncodeAV1GopRemainingFrameInfoKHR](VkVideoEncodeAV1GopRemainingFrameInfoKHR.md), [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md), [VkVideoEncodeH264GopRemainingFrameInfoKHR](VkVideoEncodeH264GopRemainingFrameInfoKHR.md), [VkVideoEncodeH264RateControlInfoKHR](VkVideoEncodeH264RateControlInfoKHR.md), [VkVideoEncodeH265GopRemainingFrameInfoKHR](VkVideoEncodeH265GopRemainingFrameInfoKHR.md), [VkVideoEncodeH265RateControlInfoKHR](VkVideoEncodeH265RateControlInfoKHR.md), or [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`
*  `videoSession` must be a valid `VkVideoSessionKHR` handle
*  If `videoSessionParameters` is not dlink:VK_NULL_HANDLE, `videoSessionParameters` must be a valid `VkVideoSessionParametersKHR` handle
*  If `referenceSlotCount` is not `0`, `pReferenceSlots` must be a valid pointer to an array of `referenceSlotCount` valid [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures
*  Both of `videoSession`, and `videoSessionParameters` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_video_queue, [VkStructureType](VkStructureType.md), tlink:VkVideoBeginCodingFlagsKHR, [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), `VkVideoSessionKHR`, `VkVideoSessionParametersKHR`, [vkCmdBeginVideoCodingKHR](vkCmdBeginVideoCodingKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoBeginCodingInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md), [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md), [VkVideoEncodeAV1GopRemainingFrameInfoKHR](VkVideoEncodeAV1GopRemainingFrameInfoKHR.md), [VkVideoEncodeAV1RateControlInfoKHR](VkVideoEncodeAV1RateControlInfoKHR.md), [VkVideoEncodeH264GopRemainingFrameInfoKHR](VkVideoEncodeH264GopRemainingFrameInfoKHR.md), [VkVideoEncodeH264RateControlInfoKHR](VkVideoEncodeH264RateControlInfoKHR.md), [VkVideoEncodeH265GopRemainingFrameInfoKHR](VkVideoEncodeH265GopRemainingFrameInfoKHR.md), [VkVideoEncodeH265RateControlInfoKHR](VkVideoEncodeH265RateControlInfoKHR.md), [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md), [vkCmdBeginVideoCodingKHR](vkCmdBeginVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md), [vkGetVideoSessionMemoryRequirementsKHR](vkGetVideoSessionMemoryRequirementsKHR.md).
