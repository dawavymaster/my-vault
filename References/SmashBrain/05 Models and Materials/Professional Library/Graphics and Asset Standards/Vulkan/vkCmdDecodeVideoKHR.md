---
title: "vkCmdDecodeVideoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/decode.adoc"
license: "CC-BY-4.0"
---

# vkCmdDecodeVideoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/decode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdDecodeVideoKHR - Launch a video decode operation

## C Specification

To launch video decode operations, call:

```c
void vkCmdDecodeVideoKHR(
    VkCommandBuffer                             commandBuffer,
    const VkVideoDecodeInfoKHR*                 pDecodeInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pDecodeInfo` is a pointer to a [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md) structure
    specifying the parameters of the video decode operations.

## Description

Each call issues one or more video decode operations.
The implicit parameter `opCount` corresponds to the number of video
decode operations issued by the command.
After calling this command, the
[active query index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active-query-index) of each
[active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active) query is incremented by `opCount`.

Currently each call to this command results in the issue of a single video
decode operation.

If the bound video session was created with
`VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR` and the `pNext`
chain of `pDecodeInfo` includes a [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
structure with its `queryPool` member specifying a valid
`VkQueryPool` handle, then this command will execute a query for each
video decode operation issued by it.

Active Reference Picture Information::

The list of [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures) used by
a video decode operation is a list of image subregions used as the source of
[reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) data and related parameters, and is
derived from the [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures provided as
the elements of the `pDecodeInfo`->pReferenceSlots array.
For each element of `pDecodeInfo`->pReferenceSlots, one or more elements
are added to the active reference picture list, as defined by the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-codec-specific-semantics).
Each element of this list contains the following information:

  * The image subregion within the image subresource
    [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by the
    [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) used as the reference
    picture.
  * The [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index the reference picture is associated
    with.
  * The codec-specific reference information related to the reference
    picture.

Reconstructed Picture Information::

Information related to the optional [reconstructed
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) used by a video decode operation is derived from the
[VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure pointed to by
`pDecodeInfo`->pSetupReferenceSlot, if not `NULL`, as defined by the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-codec-specific-semantics), and consists
of the following:

  * The image subregion within the image subresource
    [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by the
    [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) used as the
    reconstructed picture.
  * The [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index to use for picture reconstruction.
  * The codec-specific reference information related to the reconstructed
    picture.

Specifying a valid [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure in
`pDecodeInfo`->pSetupReferenceSlot is always required, unless the video
session was created with
[VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` equal to zero.
However, the DPB slot identified by
`pDecodeInfo`->pSetupReferenceSlot->slotIndex is only
[activated](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) with the [reconstructed
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) specified in
`pDecodeInfo`->pSetupReferenceSlot->pPictureResource if reference
picture setup is requested according to the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-codec-specific-semantics).

If reconstructed picture information is specified, and
`pDecodeInfo`->pSetupReferenceSlot->pPictureResource refers to a
[video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) different than that of
the [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture), but reference picture
setup is not requested, the contents of the [video
picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) corresponding to the reconstructed picture will be
undefined: after the video decode operation.

**NOTE**
Some implementations may always output the reconstructed picture or use it
as temporary storage during the video decode operation even when the
reconstructed picture is not marked for future reference.

Decode Output Picture Information::

Information related to the [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture)
used by a video decode operation is derived from
`pDecodeInfo`->dstPictureResource and any codec-specific parameters
provided in the `pDecodeInfo`->pNext chain, as defined by the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-codec-specific-semantics), and consists
of the following:

  * The image subregion within the image subresource
    [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by the
    [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) used as the decode
    output picture.
  * The codec-specific picture information related to the decode output
    picture.

Several limiting values are defined below that are referenced by the
relevant valid usage statements of this command.

  * Let `uint32_t activeReferencePictureCount` be the size of the list of
    active reference pictures used by the video decode operation.
    Unless otherwise defined, `activeReferencePictureCount` is set to
    the value of `pDecodeInfo`->referenceSlotCount.
    * If the bound video session was created with an [H.264 decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile), then let `activeReferencePictureCount` be
     the value of `pDecodeInfo`->referenceSlotCount plus the number of
     elements of the `pDecodeInfo`->pReferenceSlots array that have a
     [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure included in their
     `pNext` chain with both
     `pStdReferenceInfo`->flags.top_field_flag and
     `pStdReferenceInfo`->flags.bottom_field_flag set.
**NOTE**
This means that the elements of `pDecodeInfo`->pReferenceSlots that
include both a top and bottom field reference are counted as two separate
active reference pictures, as described in the
[active reference picture list
construction rules for H.264 decode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-active-reference-picture-info).
  * Let `VkOffset2D codedOffsetGranularity` be the minimum alignment
    requirement for the coded offset of video picture resources.
    Unless otherwise defined, the value of the `x` and `y` members
    of `codedOffsetGranularity` are `0`.
    * If the bound video session was created with an [H.264 decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile) with a
     [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md)::`pictureLayout` of
     `VK_VIDEO_DECODE_H264_PICTURE_LAYOUT_INTERLACED_SEPARATE_PLANES_BIT_KHR`,
     then `codedOffsetGranularity` is equal to
     [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md)::`fieldOffsetGranularity`,
     as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for that
     video profile.
  * Let `uint32_t dpbFrameUseCount[]` be an array of size `maxDpbSlots`,
    where `maxDpbSlots` is the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` the bound video
    session was created with, with each element indicating the number of
    times a frame associated with the corresponding DPB slot index is
    referred to by the video coding operation.
    Let the initial value of each element of the array be `0`.
    * If `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then
     `dpbFrameUseCount[i]` is incremented by one, where `i` equals
     `pDecodeInfo`->pSetupReferenceSlot->slotIndex.
     If the bound video session object was created with an
     [H.264 decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile), then
     `dpbFrameUseCount[i]` is decremented by one if either
     `pStdReferenceInfo`->flags.top_field_flag or
     `pStdReferenceInfo`->flags.bottom_field_flag is set in the
     [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure in the
     `pDecodeInfo`->pSetupReferenceSlot->pNext chain.
    * For each element of `pDecodeInfo`->pReferenceSlots,
     `dpbFrameUseCount[i]` is incremented by one, where `i` equals the
     `slotIndex` member of the corresponding element.
     If the bound video session object was created with an
     [H.264 decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile), then
     `dpbFrameUseCount[i]` is decremented by one if either
     `pStdReferenceInfo`->flags.top_field_flag or
     `pStdReferenceInfo`->flags.bottom_field_flag is set in the
     [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure in the `pNext`
     chain of the corresponding element of
     `pDecodeInfo`->pReferenceSlots.
  * Let `uint32_t dpbTopFieldUseCount[]` and `uint32_t
    dpbBottomFieldUseCount[]` be arrays of size `maxDpbSlots`, where
    `maxDpbSlots` is the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` the bound video
    session was created with, with each element indicating the number of
    times the top field or the bottom field, respectively, associated with
    the corresponding DPB slot index is referred to by the video coding
    operation.
    Let the initial value of each element of the arrays be `0`.
    * If the bound video session object was created with an
     [H.264 decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile) and
     `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then perform the
     following:
  *** If `pStdReferenceInfo`->flags.top_field_flag is set in the
      [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure in the
      `pDecodeInfo`->pSetupReferenceSlot->pNext chain, then
      `dpbTopFieldUseCount[i]` is incremented by one, where `i` equals
      `pDecodeInfo`->pSetupReferenceSlot->slotIndex.
  *** If `pStdReferenceInfo`->flags.bottom_field_flag is set in the
      [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure in the
      `pDecodeInfo`->pSetupReferenceSlot->pNext chain, then
      `dpbBottomFieldUseCount[i]` is incremented by one, where `i`
      equals `pDecodeInfo`->pSetupReferenceSlot->slotIndex.
    * If the bound video session object was created with an
     [H.264 decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile), then perform the
     following for each element of `pDecodeInfo`->pReferenceSlots:
  *** If `pStdReferenceInfo`->flags.top_field_flag is set in the
      [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure in the `pNext`
      chain of the element, then `dpbTopFieldUseCount[i]` is incremented by
      one, where `i` equals the `slotIndex` member of the element.
  *** If `pStdReferenceInfo`->flags.bottom_field_flag is set in the
      [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure in the `pNext`
      chain of the element, then `dpbBottomFieldUseCount[i]` is incremented
      by one, where `i` equals the `slotIndex` member of the
      element.

### Valid Usage
  * 
    The bound video session must have been created with a decode operation
  * 
    The bound video session must not be in [uninitialized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-uninitialized) state at the time the command is executed on the device
  * 
    For each [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active) query, the
    [active query index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active-query-index)
    corresponding to the query type of that query plus `opCount` must
    be less than or equal to the
    [last activatable query
    index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-last-activatable-query-index) corresponding to the query type of that query plus one
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure with its `queryPool`
    member specifying a valid `VkQueryPool` handle, then
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)::`queryCount` must equal
    `opCount`
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure with its `queryPool`
    member specifying a valid `VkQueryPool` handle, then all the queries
    used by the command, as specified by the [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
    structure, must be _unavailable_
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, then the
    `queryType` used to create the `queryPool` specified in the
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure included in the `pNext`
    chain of `pDecodeInfo` must be
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, then the
    `queryPool` specified in the [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
    structure included in the `pNext` chain of `pDecodeInfo` must
    have been created with a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure included
    in the `pNext` chain of [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md) identical to the
    one specified in [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`pVideoProfile`
    the bound video session was created with
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, and the
    `queryType` used to create the `queryPool` specified in the
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure included in the `pNext`
    chain of `pDecodeInfo` is
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`, then the `VkCommandPool`
    that `commandBuffer` was allocated from must have been created with
    a queue family index that supports [result
    status queries](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-result-status-only), as indicated by
    `VkQueueFamilyQueryResultStatusPropertiesKHR`::`queryResultStatusSupport`
  * 
    `pDecodeInfo`->srcBuffer must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-compatibility) with the video profile the bound video session was created
    with
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pDecodeInfo`->srcBuffer must not be a protected buffer
  * 
    `pDecodeInfo`->srcBufferOffset must be an integer multiple of
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`minBitstreamBufferOffsetAlignment`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    `pDecodeInfo`->srcBufferRange must be an integer multiple of
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`minBitstreamBufferSizeAlignment`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is not `NULL` and
    `VkVideoDecodeCapabilitiesKHR`::`flags` does not include
    `VK_VIDEO_DECODE_CAPABILITY_DPB_AND_OUTPUT_COINCIDE_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then the video picture
    resources specified by `pDecodeInfo`->dstPictureResource and
    `pDecodeInfo`->pSetupReferenceSlot->pPictureResource must not
    [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching)
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is not `NULL` and none of the
    following is true:
    * `VkVideoDecodeCapabilitiesKHR`::`flags` includes
     `VK_VIDEO_DECODE_CAPABILITY_DPB_AND_OUTPUT_DISTINCT_BIT_KHR`, as
     returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
     profile the bound video session was created with
    * the bound video session was created with the video codec operation
     `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR` and
     [VkVideoDecodeAV1ProfileInfoKHR](VkVideoDecodeAV1ProfileInfoKHR.md)::`filmGrainSupport` set to
     `VK_TRUE`, and [film grain](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-film-grain) is enabled for
     the decoded picture

then the video picture resources specified by
`pDecodeInfo`->dstPictureResource and
`pDecodeInfo`->pSetupReferenceSlot->pPictureResource must
[match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching)
  * 
    `pDecodeInfo`->dstPictureResource.imageViewBinding must be
    [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-compatibility) with the video profile the
    bound video session was created with
  * 
    The format of `pDecodeInfo`->dstPictureResource.imageViewBinding
    must match the [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`pictureFormat`
    the bound video session was created with
  * 
    `pDecodeInfo`->dstPictureResource.codedOffset must be an integer
    multiple of `codedOffsetGranularity`
  * 
    `pDecodeInfo`->dstPictureResource.codedExtent must be between
    `minCodedExtent` and `maxCodedExtent`, inclusive, the bound
    video session was created with
  * 
    `pDecodeInfo`->dstPictureResource.imageViewBinding must have been
    created with the `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` usage
    flag set
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pDecodeInfo`->dstPictureResource.imageViewBinding must not
    have been created from a protected image
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pDecodeInfo`->dstPictureResource.imageViewBinding must have
    been created from a protected image
  * 
    `pDecodeInfo`->pSetupReferenceSlot must not be `NULL` unless the
    bound video session was created with
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` equal to zero
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then
    `pDecodeInfo`->pSetupReferenceSlot->slotIndex must be less than the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` specified when the
    bound video session was created
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then
    `pDecodeInfo`->pSetupReferenceSlot->pPictureResource->codedOffset
    must be an integer multiple of `codedOffsetGranularity`
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then
    `pDecodeInfo`->pSetupReferenceSlot->pPictureResource must
    [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) one of the
    [bound reference picture resources](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#bound-reference-picture-resources)
  * 
    `activeReferencePictureCount` must be less than or equal to the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxActiveReferencePictures`
    specified when the bound video session was created
  * 
    The `slotIndex` member of each element of
    `pDecodeInfo`->pReferenceSlots must be less than the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` specified when the
    bound video session was created
  * 
    The `codedOffset` member of the [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md)
    structure pointed to by the `pPictureResource` member of each
    element of `pDecodeInfo`->pReferenceSlots must be an integer
    multiple of `codedOffsetGranularity`
  * 
    The `pPictureResource` member of each element of
    `pDecodeInfo`->pReferenceSlots must
    [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) one of the
    [bound reference picture resources](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#bound-reference-picture-resources)
    associated with the DPB slot index specified in the `slotIndex`
    member of that element
  * 
    Each video picture resource corresponding to the `pPictureResource`
    member specified in the elements of `pDecodeInfo`->pReferenceSlots
    must be [unique](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-uniqueness) within
    `pDecodeInfo`->pReferenceSlots
  * 
    All elements of `dpbFrameUseCount` must be less than or equal to
    `1`
  * 
    All elements of `dpbTopFieldUseCount` must be less than or equal to
    `1`
  * 
    All elements of `dpbBottomFieldUseCount` must be less than or equal
    to `1`
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is `NULL` or
    `pDecodeInfo`->pSetupReferenceSlot->pPictureResource does not
    [refer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to the same image
    subresource as `pDecodeInfo`->dstPictureResource, then the image
    subresource [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by
    `pDecodeInfo`->dstPictureResource must be in the
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DST_KHR` layout at the time the video
    decode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is not `NULL` and
    `pDecodeInfo`->pSetupReferenceSlot->pPictureResource
    [refers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to the same image
    subresource as `pDecodeInfo`->dstPictureResource, then the image
    subresource [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by
    `pDecodeInfo`->dstPictureResource must be in the
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR` layout at the time the video
    decode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then the image
    subresource [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by
    `pDecodeInfo`->pSetupReferenceSlot->pPictureResource must be in the
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR` layout at the time the video
    decode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    The image subresource [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to
    by the `pPictureResource` member of each element of
    `pDecodeInfo`->pReferenceSlots must be in the
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR` layout at the time the video
    decode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the `pNext`
    chain of `pDecodeInfo` must include a
    [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` but was not created
    with [interlaced frame support](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-interlaced-support), then
    the [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-output-picture-info) must
    represent a frame
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then all elements of
    the `pSliceOffsets` member of the
    [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must be less than
    `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then there must be
    a bound video session parameters object if any of the following
    conditions are not met:
    * the bound video session was created with
     `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`
    * the `pNext` chain of `pDecodeInfo` includes a
     [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md) structure
    * the `pStdSPS` member of the
     [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md) structure
     included in the `pNext` chain of `pDecodeInfo` is not `NULL`
    * the `pStdPPS` member of the
     [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md) structure
     included in the `pNext` chain of `pDecodeInfo` is not `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH264SequenceParameterSet` entry with
    `seq_parameter_set_id` matching
    `StdVideoDecodeH264PictureInfo`::`seq_parameter_set_id` that is
    provided in the `pStdPictureInfo` member of the
    [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
    , unless the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR` and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md) structure, and its
    `pStdSPS` member is not equal to `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`, and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md) structure with a
    non-`NULL` `pStdSPS` member, then
    `pStdSPS`->seq_parameter_set_id must equal
    `StdVideoDecodeH264PictureInfo`::`seq_parameter_set_id` provided
    in the `pStdPictureInfo` member of the
    [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH264PictureParameterSet` entry with
    `seq_parameter_set_id` and `pic_parameter_set_id` matching
    `StdVideoDecodeH264PictureInfo`::`seq_parameter_set_id` and
    `StdVideoDecodeH264PictureInfo`::`pic_parameter_set_id`,
    respectively, that are provided in the `pStdPictureInfo` member of
    the [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
    , unless the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR` and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md) structure, and its
    `pStdPPS` member is not equal to `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`, and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md) structure with a
    non-`NULL` `pStdPPS` member, then
    `pStdPPS`->seq_parameter_set_id and
    `pStdPPS`->pic_parameter_set_id must equal
    `StdVideoDecodeH264PictureInfo`::`seq_parameter_set_id` and
    `StdVideoDecodeH264PictureInfo`::`pic_parameter_set_id`,
    respectively, provided in the `pStdPictureInfo` member of the
    [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    `pNext` chain of `pDecodeInfo`->pSetupReferenceSlot must
    include a [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` but was not created
    with [interlaced frame support](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-interlaced-support), and
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-reconstructed-picture-info) must
    represent a frame
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the `pNext`
    chain of each element of `pDecodeInfo`->pReferenceSlots must
    include a [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` but was not created
    with [interlaced frame support](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-interlaced-support), then
    each [active reference
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-active-reference-picture-info) corresponding to the elements of
    `pDecodeInfo`->pReferenceSlots must represent a frame
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`,
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, and the
    [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-output-picture-info) represents a
    frame, then the [reconstructed
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-reconstructed-picture-info) must also represent a frame
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`,
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, and the
    [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-output-picture-info) represents a
    top field, then the
    [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-reconstructed-picture-info) must
    also represent a top field
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`,
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, and the
    [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-output-picture-info) represents a
    bottom field, then the [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-reconstructed-picture-info) must also represent a bottom field
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and an
    [active reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-active-reference-picture-info)
    corresponding to any element of `pDecodeInfo`->pReferenceSlots
    represents a frame, then the DPB slot index of the bound video session
    specified by the `slotIndex` member of that element must be
    currently associated with a frame picture
    [matching](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) the video picture resource
    specified by the `pPictureResource` member of the same element at
    the time the command is executed on the device
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and an
    [active reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-active-reference-picture-info)
    corresponding to any element of `pDecodeInfo`->pReferenceSlots
    represents a top field, then the DPB slot index of the bound video
    session specified by the `slotIndex` member of that element must be
    currently associated with a top field picture
    [matching](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) the video picture resource
    specified by the `pPictureResource` member of the same element at
    the time the command is executed on the device
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and an
    [active reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-active-reference-picture-info)
    corresponding to any element of `pDecodeInfo`->pReferenceSlots
    represents a bottom field, then the DPB slot index of the bound video
    session specified by the `slotIndex` member of that element must be
    currently associated with a bottom field picture
    [matching](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) the video picture resource
    specified by the `pPictureResource` member of the same element at
    the time the command is executed on the device
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the `pNext`
    chain of `pDecodeInfo` must include a
    [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then all elements of
    the `pSliceSegmentOffsets` member of the
    [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must be less than
    `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then there must be
    a bound video session parameters object if any of the following
    conditions are not met:
    * the bound video session was created with
     `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`
    * the `pNext` chain of `pDecodeInfo` includes a
     [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure
    * the `pStdVPS` member of the
     [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure
     included in the `pNext` chain of `pDecodeInfo` is not `NULL`
    * the `pStdSPS` member of the
     [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure
     included in the `pNext` chain of `pDecodeInfo` is not `NULL`
    * the `pStdPPS` member of the
     [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure
     included in the `pNext` chain of `pDecodeInfo` is not `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH265VideoParameterSet` entry with
    `vps_video_parameter_set_id` matching
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id`
    that is provided in the `pStdPictureInfo` member of the
    [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
    , unless the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR` and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure, and its
    `pStdVPS` member is not equal to `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`, and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure with a
    non-`NULL` `pStdVPS` member, then
    `pStdVPS`->vps_video_parameter_set_id must equal
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id`
    provided in the `pStdPictureInfo` member of the
    [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH265SequenceParameterSet` entry with
    `sps_video_parameter_set_id` and `sps_seq_parameter_set_id`
    matching
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id` and
    `StdVideoDecodeH265PictureInfo`::`pps_seq_parameter_set_id`,
    respectively, that are provided in the `pStdPictureInfo` member of
    the [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
    , unless the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR` and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure, and its
    `pStdSPS` member is not equal to `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`, and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure with a
    non-`NULL` `pStdSPS` member, then
    `pStdSPS`->sps_video_parameter_set_id and
    `pStdSPS`->sps_seq_parameter_set_id must equal
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id` and
    `StdVideoDecodeH265PictureInfo`::`pps_seq_parameter_set_id`,
    respectively, provided in the `pStdPictureInfo` member of the
    [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH265PictureParameterSet` entry with
    `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, and
    `pps_pic_parameter_set_id` matching
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id`,
    `StdVideoDecodeH265PictureInfo`::`pps_seq_parameter_set_id`, and
    `StdVideoDecodeH265PictureInfo`::`pps_pic_parameter_set_id`,
    respectively, that are provided in the `pStdPictureInfo` member of
    the [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
    , unless the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR` and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure, and its
    `pStdPPS` member is not equal to `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and with
    `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`, and the
    `pNext` chain of `pDecodeInfo` includes a
    [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md) structure with a
    non-`NULL` `pStdPPS` member, then
    `pStdPPS`->sps_video_parameter_set_id,
    `pStdPPS`->pps_seq_parameter_set_id, and
    `pStdPPS`->pps_pic_parameter_set_id must equal
    `StdVideoDecodeH265PictureInfo`::`sps_video_parameter_set_id`,
    `StdVideoDecodeH265PictureInfo`::`pps_seq_parameter_set_id`, and
    `StdVideoDecodeH265PictureInfo`::`pps_pic_parameter_set_id`,
    respectively, provided in the `pStdPictureInfo` member of the
    [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    `pNext` chain of `pDecodeInfo`->pSetupReferenceSlot must
    include a [VkVideoDecodeH265DpbSlotInfoKHR](VkVideoDecodeH265DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the `pNext`
    chain of each element of `pDecodeInfo`->pReferenceSlots must
    include a [VkVideoDecodeH265DpbSlotInfoKHR](VkVideoDecodeH265DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the `pNext`
    chain of `pDecodeInfo` must include a
    [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    `uncompressedHeaderOffset` member of the
    [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must be less than
    `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    `compressedHeaderOffset` member of the
    [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must be less than
    `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    `tilesOffset` member of the [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md)
    structure included in the `pNext` chain of `pDecodeInfo` must
    be less than `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then each element of
    the `referenceNameSlotIndices` array member of the
    [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must either be negative or must
    equal the `slotIndex` member of one of the elements of
    `pDecodeInfo`->pReferenceSlots
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the
    `slotIndex` member of each element of
    `pDecodeInfo`->pReferenceSlots must equal one of the elements of
    the `referenceNameSlotIndices` array member of the
    [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR` and
    [VkVideoDecodeAV1ProfileInfoKHR](VkVideoDecodeAV1ProfileInfoKHR.md)::`filmGrainSupport` set to
    `VK_FALSE`, then [film grain](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-film-grain) must not be
    enabled for the decoded picture
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`,
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, and
    [film grain](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-av1-film-grain) is enabled for the decoded picture,
    then the video picture resources specified by
    `pDecodeInfo`->dstPictureResource and
    `pDecodeInfo`->pSetupReferenceSlot->pPictureResource must not
    [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching)
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then the `pNext`
    chain of `pDecodeInfo` must include a
    [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then the
    `frameHeaderOffset` member of the
    [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must be less than
    `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then all elements of
    the `pTileOffsets` member of the
    [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must be less than
    `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then for each element
    $i$ of the `pTileOffsets` and `pTileSizes` members of the
    [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`, the sum of `pTileOffsets`[i]
    and `pTileSizes`[i] must be less than or equal to
    `pDecodeInfo`->srcBufferRange
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR` and
    `pDecodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    `pNext` chain of `pDecodeInfo`->pSetupReferenceSlot must
    include a [VkVideoDecodeAV1DpbSlotInfoKHR](VkVideoDecodeAV1DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then the `pNext`
    chain of each element of `pDecodeInfo`->pReferenceSlots must
    include a [VkVideoDecodeAV1DpbSlotInfoKHR](VkVideoDecodeAV1DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then each element of
    the `referenceNameSlotIndices` array member of the
    [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo` must either be negative or must
    equal the `slotIndex` member of one of the elements of
    `pDecodeInfo`->pReferenceSlots
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then the
    `slotIndex` member of each element of
    `pDecodeInfo`->pReferenceSlots must equal one of the elements of
    the `referenceNameSlotIndices` array member of the
    [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pDecodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then there must be a
    bound video session parameters object if any of the following conditions
    are not met:
    * the bound video session was created with
     `VK_VIDEO_SESSION_CREATE_INLINE_SESSION_PARAMETERS_BIT_KHR`
    * the `pNext` chain of `pDecodeInfo` includes a
     [VkVideoDecodeAV1InlineSessionParametersInfoKHR](VkVideoDecodeAV1InlineSessionParametersInfoKHR.md) structure
    * the `pStdSequenceHeader` member of the
     [VkVideoDecodeAV1InlineSessionParametersInfoKHR](VkVideoDecodeAV1InlineSessionParametersInfoKHR.md) structure included
     in the `pNext` chain of `pDecodeInfo` is not `NULL`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pDecodeInfo` must be a valid pointer to a valid [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_VIDEO_DECODE_BIT_KHR` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called inside of a video coding scope
*  `commandBuffer` must be a primary [VkCommandBuffer](VkCommandBuffer.md)

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary|Outside|Inside|VK_QUEUE_VIDEO_DECODE_BIT_KHR|Action
```

### Conditional Rendering
vkCmdDecodeVideoKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_video_decode_queue, [VkCommandBuffer](VkCommandBuffer.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdDecodeVideoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoDecodeAV1DpbSlotInfoKHR](VkVideoDecodeAV1DpbSlotInfoKHR.md), [VkVideoDecodeAV1InlineSessionParametersInfoKHR](VkVideoDecodeAV1InlineSessionParametersInfoKHR.md), [VkVideoDecodeAV1PictureInfoKHR](VkVideoDecodeAV1PictureInfoKHR.md), [VkVideoDecodeAV1ProfileInfoKHR](VkVideoDecodeAV1ProfileInfoKHR.md), [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md), [VkVideoDecodeH264DpbSlotInfoKHR](VkVideoDecodeH264DpbSlotInfoKHR.md), [VkVideoDecodeH264InlineSessionParametersInfoKHR](VkVideoDecodeH264InlineSessionParametersInfoKHR.md), [VkVideoDecodeH264PictureInfoKHR](VkVideoDecodeH264PictureInfoKHR.md), [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md), [VkVideoDecodeH265DpbSlotInfoKHR](VkVideoDecodeH265DpbSlotInfoKHR.md), [VkVideoDecodeH265InlineSessionParametersInfoKHR](VkVideoDecodeH265InlineSessionParametersInfoKHR.md), [VkVideoDecodeH265PictureInfoKHR](VkVideoDecodeH265PictureInfoKHR.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoDecodeVP9PictureInfoKHR](VkVideoDecodeVP9PictureInfoKHR.md), [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md), [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
