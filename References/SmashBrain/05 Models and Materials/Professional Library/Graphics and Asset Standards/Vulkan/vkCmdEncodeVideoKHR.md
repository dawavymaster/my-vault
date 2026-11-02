---
title: "vkCmdEncodeVideoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# vkCmdEncodeVideoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdEncodeVideoKHR - Launch video encode operations

## C Specification

To launch video encode operations, call:

```c
void vkCmdEncodeVideoKHR(
    VkCommandBuffer                             commandBuffer,
    const VkVideoEncodeInfoKHR*                 pEncodeInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pEncodeInfo` is a pointer to a [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md) structure
    specifying the parameters of the video encode operations.

## Description

Each call issues one or more video encode operations.
The implicit parameter `opCount` corresponds to the number of video
encode operations issued by the command.
After calling this command, the
[active query index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active-query-index) of each
[active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active) query is incremented by `opCount`.

Currently each call to this command results in the issue of a single video
encode operation.

If the bound video session was created with
`VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR` and the `pNext`
chain of `pEncodeInfo` includes a [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
structure with its `queryPool` member specifying a valid
`VkQueryPool` handle, then this command will execute a query for each
video encode operation issued by it.

Active Reference Picture Information::

The list of [active reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-reference-pictures) used by
a video encode operation is a list of image subregions used as the source of
[reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) data and related parameters, and is
derived from the [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures provided as
the elements of the `pEncodeInfo`->pReferenceSlots array.
For each element of `pEncodeInfo`->pReferenceSlots, one or more elements
are added to the active reference picture list, as defined by the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-codec-specific-semantics).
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
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) used by a video encode operation is derived from the
[VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure pointed to by
`pEncodeInfo`->pSetupReferenceSlot, if not `NULL`, as defined by the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-codec-specific-semantics), and consists
of the following:

  * The image subregion within the image subresource
    [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by the
    [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) used as the
    reconstructed picture.
  * The [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index to use for picture reconstruction.
  * The codec-specific reference information related to the reconstructed
    picture.

Specifying a valid [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structure in
`pEncodeInfo`->pSetupReferenceSlot is always required, unless the video
session was created with
[VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` equal to zero.
However, the DPB slot identified by
`pEncodeInfo`->pSetupReferenceSlot->slotIndex is only
[activated](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) with the [reconstructed
picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) specified in
`pEncodeInfo`->pSetupReferenceSlot->pPictureResource if reference
picture setup is requested according to the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-codec-specific-semantics).

If reconstructed picture information is specified, but reference picture
setup is not requested, according to the codec-specific semantics, the
contents of the [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources)
corresponding to the reconstructed picture will be undefined: after the
video encode operation.

**NOTE**
Some implementations may always output the reconstructed picture or use it
as temporary storage during the video encode operation even when the
reconstructed picture is not marked for future reference.

Encode Input Picture Information::

Information related to the [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture)
used by a video encode operation is derived from
`pEncodeInfo`->srcPictureResource and any codec-specific parameters
provided in the `pEncodeInfo`->pNext chain, as defined by the
[codec-specific semantics](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-codec-specific-semantics), and consists
of the following:

  * The image subregion within the image subresource
    [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by the
    [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) used as the encode
    input picture.
  * The codec-specific picture information related to the encoded picture.

Several limiting values are defined below that are referenced by the
relevant valid usage statements of this command.

  * Let `uint32_t activeReferencePictureCount` be the size of the list of
    active reference pictures used by the video encode operation.
    Unless otherwise defined, `activeReferencePictureCount` is set to
    the value of `pEncodeInfo`->referenceSlotCount.
  * Let `VkOffset2D codedOffsetGranularity` be the minimum alignment
    requirement for the coded offset of video picture resources.
    Unless otherwise defined, the value of the `x` and `y` members
    of `codedOffsetGranularity` are `0`.
  * Let `uint32_t dpbFrameUseCount[]` be an array of size `maxDpbSlots`,
    where `maxDpbSlots` is the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` the bound video
    session was created with, with each element indicating the number of
    times a frame associated with the corresponding DPB slot index is
    referred to by the video coding operation.
    Let the initial value of each element of the array be `0`.
    * If `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then
     `dpbFrameUseCount[i]` is incremented by one, where `i` equals
     `pEncodeInfo`->pSetupReferenceSlot->slotIndex.
    * For each element of `pEncodeInfo`->pReferenceSlots,
     `dpbFrameUseCount[i]` is incremented by one, where `i` equals the
     `slotIndex` member of the corresponding element.
  * If there is a bound video session parameters object created with
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`,
    then let `VkExtent2D quantizationMapTexelSize` be the
    [quantization map texel size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-map-texel-size) the
    bound video session parameters object was created with.
  * Let `VkExtent2D maxCodingBlockSize` be the maximum codec-specific coding
    block size that may be used by the video encode operation.
    * If the bound video session object was created with an
     [H.264 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-profile), then let
     `maxCodingBlockSize` be equal to the size of an H.264 macroblock,
     i.e. `{16,16}`.
    * If the bound video session object was created with an
     [H.265 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-profile), then let
     `maxCodingBlockSize` be equal to the maximum H.265 coding block
     size that may be used by the video encode operation derived as the
     maximum of the CTB sizes corresponding to the
     `VkVideoEncodeH265CtbSizeFlagBitsKHR` bits set in
     [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`ctbSizes`, as returned by
     [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
     bound video session was created with.
    * If the bound video session object was created with an
     [AV1 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-profile), then let
     `maxCodingBlockSize` be equal to the maximum AV1 superblock size
     that may be used by the video encode operation derived as the maximum
     of the superblock sizes corresponding to the
     `VkVideoEncodeAV1SuperblockSizeFlagBitsKHR` bits set in
     [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`superblockSizes`, as
     returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
     profile the bound video session was created with.
    * Otherwise, `maxCodingBlockSize` is undefined:.
  * If `maxCodingBlockSize` is defined, then let `VkExtent2D
    minCodingBlockExtent` be the coded extent of the
    [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) expressed in terms of
    codec-specific coding blocks, assuming the maximum size of such coding
    blocks, as defined by `maxCodingBlockSize`, calculated from the
    value of the `codedExtent` member of
    `pEncodeInfo`->srcPictureResource as follows:
    * $`minCodingBlockExtent`.width = (`codedExtent`.width +
     `maxCodingBlockSize`.width - 1) / `maxCodingBlockSize`.width$
    * $`minCodingBlockExtent`.height = (`codedExtent`.height +
     `maxCodingBlockSize`.height - 1) / `maxCodingBlockSize`.height$
  * If the bound video session object was created with an
    [H.264 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-profile), then:
    * Let `StdVideoH264PictureType h264PictureType` be the picture type of
     the encoded picture set to the value of
     `pStdPictureInfo`->primary_pic_type specified in the
     [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
     `pEncodeInfo`->pNext chain.
    * Let `StdVideoH264PictureType h264L0PictureTypes[]` and
     `StdVideoH264PictureType h264L1PictureTypes[]` be the picture types of
     the reference pictures in the L0 and L1 reference lists, respectively.
     If `pStdPictureInfo`->pRefLists specified in the
     [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
     `pEncodeInfo`->pNext chain is not `NULL`, then for each reference
     index specified in the elements of the
     `pStdPictureInfo`->pRefLists->RefPicList0 and
     `pStdPictureInfo`->pRefLists->RefPicList1 arrays, if the reference
     index is not `STD_VIDEO_H264_NO_REFERENCE_PICTURE`,
     `pStdReferenceInfo`->primary_pic_type is added to
     `h264L0PictureTypes` or `h264L1PictureTypes`, respectively,
     where `pStdReferenceInfo` is the member of the
     [VkVideoEncodeH264DpbSlotInfoKHR](VkVideoEncodeH264DpbSlotInfoKHR.md) structure included in the
     `pNext` chain of the element of `pEncodeInfo`->pReferenceSlots
     for which `slotIndex` equals the reference index in question.
  * If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and with the
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes)
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, and the `pNext` chain
    of `pEncodeInfo` includes a `VkVideoEncodeIntraRefreshInfoKHR`
    structure, then let `uint32_t intraRefreshH264SliceIndex` be the
    [intra refresh index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-index) specified in
    `VkVideoEncodeIntraRefreshInfoKHR`::`intraRefreshIndex`.
    Otherwise `intraRefreshH264SliceIndex` is not defined.
  * If the bound video session object was created with an
    [H.265 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-profile), then:
    * Let `StdVideoH265PictureType h265PictureType` be the picture type of
     the encoded picture set to the value of `pStdPictureInfo`->pic_type
     specified in the [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure
     included in the `pEncodeInfo`->pNext chain.
    * Let `StdVideoH265PictureType h265L0PictureTypes[]` and
     `StdVideoH265PictureType h265L1PictureTypes[]` be the picture types of
     the reference pictures in the L0 and L1 reference lists, respectively.
     If `pStdPictureInfo`->pRefLists specified in the
     [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
     `pEncodeInfo`->pNext chain is not `NULL`, then for each reference
     index specified in the elements of the
     `pStdPictureInfo`->pRefLists->RefPicList0 and
     `pStdPictureInfo`->pRefLists->RefPicList1 arrays, if the reference
     index is not `STD_VIDEO_H265_NO_REFERENCE_PICTURE`,
     `pStdReferenceInfo`->pic_type is added to `h265L0PictureTypes`
     or `h265L1PictureTypes`, respectively, where
     `pStdReferenceInfo` is the member of the
     [VkVideoEncodeH265DpbSlotInfoKHR](VkVideoEncodeH265DpbSlotInfoKHR.md) structure included in the
     `pNext` chain of the element of `pEncodeInfo`->pReferenceSlots
     for which `slotIndex` equals the reference index in question.
  * If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and with the
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes)
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, and the `pNext` chain
    of `pEncodeInfo` includes a `VkVideoEncodeIntraRefreshInfoKHR`
    structure, then let `uint32_t intraRefreshH265SliceSegmentIndex` be the
    [intra refresh index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-index) specified in
    `VkVideoEncodeIntraRefreshInfoKHR`::`intraRefreshIndex`.
    Otherwise `intraRefreshH265SliceSegmentIndex` is not defined.
  * If the bound video session object was created with an
    [AV1 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-profile), then:
    * If the `primaryReferenceCdfOnly` member of the
     [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
     `pEncodeInfo`->pNext chain is set to `VK_TRUE`, then let
     `int32_t cdfOnlyReferenceIndex` be the value of
     [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo`->primary_ref_frame.
    * Otherwise let `int32_t cdfOnlyReferenceIndex` be `-1`.

### Valid Usage
  * 
    The bound video session must have been created with an encode operation
  * 
    The bound video session must not be in [uninitialized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-uninitialized) state at the time the command is executed on the device
  * 
    If there is a bound video session parameters object, then it must have
    been created with the currently set [video encode
    quality level](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quality-level) for the bound video session at the time the command is
    executed on the device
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
    `pNext` chain of `pEncodeInfo` includes a
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure with its `queryPool`
    member specifying a valid `VkQueryPool` handle, then
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)::`queryCount` must equal
    `opCount`
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, and the
    `pNext` chain of `pEncodeInfo` includes a
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure with its `queryPool`
    member specifying a valid `VkQueryPool` handle, then all the queries
    used by the command, as specified by the [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
    structure, must be _unavailable_
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, then the
    `queryType` used to create the `queryPool` specified in the
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure included in the `pNext`
    chain of `pEncodeInfo` must be
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR` or
    `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR`
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, then the
    `queryPool` specified in the [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` must
    have been created with a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure included
    in the `pNext` chain of [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md) identical to the
    one specified in [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`pVideoProfile`
    the bound video session was created with
  * 
    If the bound video session was created with
    `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`, and the
    `queryType` used to create the `queryPool` specified in the
    [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md) structure included in the `pNext`
    chain of `pEncodeInfo` is
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`, then the `VkCommandPool`
    that `commandBuffer` was allocated from must have been created with
    a queue family index that supports [result
    status queries](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-result-status-only), as indicated by
    `VkQueueFamilyQueryResultStatusPropertiesKHR`::`queryResultStatusSupport`
  * 
    `pEncodeInfo`->dstBuffer must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-compatibility) with the video profile the bound video session was created
    with
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pEncodeInfo`->dstBuffer must not be a protected buffer
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pEncodeInfo`->dstBuffer must be a protected buffer
  * 
    `pEncodeInfo`->dstBufferOffset must be an integer multiple of
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`minBitstreamBufferOffsetAlignment`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    `pEncodeInfo`->dstBufferRange must be an integer multiple of
    [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`minBitstreamBufferSizeAlignment`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with
  * 
    `pEncodeInfo`->srcPictureResource.imageViewBinding must be
    [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-compatibility) with the video profile the
    bound video session was created with
  * 
    The format of `pEncodeInfo`->srcPictureResource.imageViewBinding
    must match the [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`pictureFormat`
    the bound video session was created with
  * 
    `pEncodeInfo`->srcPictureResource.codedOffset must be an integer
    multiple of `codedOffsetGranularity`
  * 
    `pEncodeInfo`->srcPictureResource.codedExtent must be between
    `minCodedExtent` and `maxCodedExtent`, inclusive, the bound
    video session was created with
  * 
    `pEncodeInfo`->srcPictureResource.imageViewBinding must have been
    created with the `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR` usage
    flag set
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pEncodeInfo`->srcPictureResource.imageViewBinding must not
    have been created from a protected image
  * 
    `pEncodeInfo`->pSetupReferenceSlot must not be `NULL` unless the
    bound video session was created with
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` equal to zero
  * 
    If `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then
    `pEncodeInfo`->pSetupReferenceSlot->slotIndex must be less than the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` specified when the
    bound video session was created
  * 
    If `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then
    `pEncodeInfo`->pSetupReferenceSlot->pPictureResource->codedOffset
    must be an integer multiple of `codedOffsetGranularity`
  * 
    If `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then
    `pEncodeInfo`->pSetupReferenceSlot->pPictureResource must
    [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) one of the
    [bound reference picture resources](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#bound-reference-picture-resources)
  * 
    `activeReferencePictureCount` must be less than or equal to the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxActiveReferencePictures`
    specified when the bound video session was created
  * 
    The `slotIndex` member of each element of
    `pEncodeInfo`->pReferenceSlots must be less than the
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`maxDpbSlots` specified when the
    bound video session was created
  * 
    The `codedOffset` member of the [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md)
    structure pointed to by the `pPictureResource` member of each
    element of `pEncodeInfo`->pReferenceSlots must be an integer
    multiple of `codedOffsetGranularity`
  * 
    The `pPictureResource` member of each element of
    `pEncodeInfo`->pReferenceSlots must
    [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) one of the
    [bound reference picture resources](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#bound-reference-picture-resources)
    associated with the DPB slot index specified in the `slotIndex`
    member of that element
  * 
    Each video picture resource corresponding to the `pPictureResource`
    member specified in the elements of `pEncodeInfo`->pReferenceSlots
    must be [unique](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-uniqueness) within
    `pEncodeInfo`->pReferenceSlots
  * 
    All elements of `dpbFrameUseCount` must be less than or equal to
    `1`
  * 
    The image subresource [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to
    by `pEncodeInfo`->srcPictureResource must be in the
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_SRC_KHR` layout at the time the video
    encode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then the image
    subresource [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to by
    `pEncodeInfo`->pSetupReferenceSlot->pPictureResource must be in the
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR` layout at the time the video
    encode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    The image subresource [referred](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-image-subresource-reference) to
    by the `pPictureResource` member of each element of
    `pEncodeInfo`->pReferenceSlots must be in the
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR` layout at the time the video
    encode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_WITH_QUANTIZATION_DELTA_MAP_BIT_KHR`, then the
    bound video session must have been created with
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_WITH_EMPHASIS_MAP_BIT_KHR`, then the bound video
    session must have been created with
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_EMPHASIS_MAP_BIT_KHR`
  * 
    If the current [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR` or
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then
    `pEncodeInfo`->flags must not include
    `VK_VIDEO_ENCODE_WITH_EMPHASIS_MAP_BIT_KHR`
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_WITH_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_VIDEO_ENCODE_WITH_EMPHASIS_MAP_BIT_KHR`, then the `pNext`
    chain of `pEncodeInfo` must include a
    [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md) structure with its
    `quantizationMap` member specifying a valid `VkImageView` handle
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_WITH_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_VIDEO_ENCODE_WITH_EMPHASIS_MAP_BIT_KHR`, then the
    `VkImageView` specified by the `quantizationMap` member of the
    [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md) structure included in the
    `pNext` chain must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-compatibility)
    with the video profile the bound video session was created with
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_WITH_QUANTIZATION_DELTA_MAP_BIT_KHR`, then the
    `VkImageView` specified by the `quantizationMap` member of the
    [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must have been created with the
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` usage
    flag set
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_WITH_EMPHASIS_MAP_BIT_KHR`, then the
    `VkImageView` specified by the `quantizationMap` member of the
    [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must have been created with the
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` usage flag set
  * 
    If an instance of the [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md)
    structure is included in the `pNext` chain of `pEncodeInfo`, its
    `quantizationMap` member is not dlink:VK_NULL_HANDLE,
    `commandBuffer` is an unprotected command buffer, and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md)::`quantizationMap`
    must not have been created from a protected image
  * 
    If an instance of the [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md)
    structure is included in the `pNext` chain of `pEncodeInfo` and
    its `quantizationMap` member is not dlink:VK_NULL_HANDLE, then the
    image subresource range referenced by `quantizationMap` must be in
    the `VK_IMAGE_LAYOUT_VIDEO_ENCODE_QUANTIZATION_MAP_KHR` layout at
    the time the video encode operation is executed on the device
    , unless the [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo) feature is enabled, in which case it
    may be in the `VK_IMAGE_LAYOUT_GENERAL` layout
  * 
    If an instance of the [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md)
    structure is included in the `pNext` chain of `pEncodeInfo` and
    its `quantizationMap` member is not dlink:VK_NULL_HANDLE, and there
    is a bound video session parameters object, then the bound video session
    parameters object must have been created with
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`
  * 
    If an instance of the [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md)
    structure is included in the `pNext` chain of `pEncodeInfo`, its
    `quantizationMap` member is not dlink:VK_NULL_HANDLE, and there is a
    bound video session parameters object created with
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`,
    then `quantizationMapExtent` must equal
    ${lceil}`pEncodeInfo`->srcPictureResource.codedExtent /
    `quantizationMapTexelSize`{rceil}$
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, then the
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes) the bound video
    session was created with must not be
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_NONE_KHR`
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, then
    `activeReferencePictureCount` must be less than or equal to
    [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md)::`maxIntraRefreshActiveReferencePictures`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, then the `pNext` chain
    of `pEncodeInfo` must include a
    `VkVideoEncodeIntraRefreshInfoKHR` structure
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, then the
    `intraRefreshCycleDuration` member of the
    `VkVideoEncodeIntraRefreshInfoKHR` structure included in the
    `pNext` chain of `pEncodeInfo` must not be zero
  * 
    If `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, then the
    `intraRefreshIndex` member of the
    `VkVideoEncodeIntraRefreshInfoKHR` structure included in the
    `pNext` chain of `pEncodeInfo` must be less than
    `VkVideoEncodeIntraRefreshInfoKHR`::`intraRefreshCycleDuration`
  * 
    If the `pNext` chain of any element of
    `pEncodeInfo`->pReferenceSlots includes a
    `VkVideoReferenceIntraRefreshInfoKHR` structure with a non-zero
    `dirtyIntraRefreshRegions` member, then `pEncodeInfo`->flags
    must include `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`
  * 
    If the `pNext` chain of any element of
    `pEncodeInfo`->pReferenceSlots includes a
    `VkVideoReferenceIntraRefreshInfoKHR` structure with a non-zero
    `dirtyIntraRefreshRegions` member, then for each such element
    `dirtyIntraRefreshRegions` must equal
    `intraRefreshCycleDuration` minus `intraRefreshIndex` where
    `intraRefreshCycleDuration` and `intraRefreshIndex` are the
    members of the `VkVideoEncodeIntraRefreshInfoKHR` structure included
    in the `pNext` chain of `pEncodeInfo`
  * 
    If the `pNext` chain of `pEncodeInfo` includes a
    `VkVideoEncodeIntraRefreshInfoKHR` structure, then its
    `intraRefreshCycleDuration` member must be zero or must be between
    `2` and
    [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md)::`maxIntraRefreshCycleDuration`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the `pNext`
    chain of `pEncodeInfo` must include a
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH264SequenceParameterSet` entry with
    `seq_parameter_set_id` matching
    `StdVideoEncodeH264PictureInfo`::`seq_parameter_set_id` that is
    provided in the `pStdPictureInfo` member of the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH264PictureParameterSet` entry with
    `seq_parameter_set_id` and `pic_parameter_set_id` matching
    `StdVideoEncodeH264PictureInfo`::`seq_parameter_set_id` and
    `StdVideoEncodeH264PictureInfo`::`pic_parameter_set_id`,
    respectively, that are provided in the `pStdPictureInfo` member of
    the [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    `pNext` chain of `pEncodeInfo`->pSetupReferenceSlot must
    include a [VkVideoEncodeH264DpbSlotInfoKHR](VkVideoEncodeH264DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the `pNext`
    chain of each element of `pEncodeInfo`->pReferenceSlots must
    include a [VkVideoEncodeH264DpbSlotInfoKHR](VkVideoEncodeH264DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is not
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then
    [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md)::`constantQp` must be zero
    for each element of the `pNaluSliceEntries` member of the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then
    [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md)::`constantQp` must be
    between [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`minQp` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`maxQp`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, for each element of the
    `pNaluSliceEntries` member of the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_PER_SLICE_CONSTANT_QP_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then
    [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md)::`constantQp` must have the
    same value for each element of the `pNaluSliceEntries` member of the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the
    `naluSliceEntryCount` member of the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must be less than or equal to
    `minCodingBlockExtent`.width multiplied by
    `minCodingBlockExtent`.height
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_ROW_UNALIGNED_SLICE_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then the
    `naluSliceEntryCount` member of the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must be less than or equal to
    `minCodingBlockExtent`.height
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and with an
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes) other than
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, and
    [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md)::`partitionIndependentIntraRefreshRegions`
    is `VK_FALSE`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, then the `naluSliceEntryCount`
    member of the [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included
    in the `pNext` chain of `pEncodeInfo` must equal `1`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and with the
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes)
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    and `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, then the
    `naluSliceEntryCount` member of the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must equal the
    `intraRefreshCycleDuration` member of the
    `VkVideoEncodeIntraRefreshInfoKHR` structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If `intraRefreshH264SliceIndex` is defined, then
    `pNaluSliceEntries`[`intraRefreshH264SliceIndex`].`pStdSliceHeader`->slice_type
    must be `STD_VIDEO_H264_SLICE_TYPE_I` in the
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and with the
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes)
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, and
    [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md)::`nonRectangularIntraRefreshRegions`
    is `VK_FALSE`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, then the `naluSliceEntryCount`
    member of the [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included
    in the `pNext` chain of `pEncodeInfo` must be less than or
    equal to `minCodingBlockExtent`.height
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`,
    `h264PictureType` is `STD_VIDEO_H264_PICTURE_TYPE_B`, and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_B_PICTURE_INTRA_REFRESH_BIT_KHR`,
    then `pEncodeInfo`->flags must not include
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_DIFFERENT_SLICE_TYPE_BIT_KHR`, then
    `pNaluSliceEntries`[$i$].`pStdSliceHeader`->slice_type must
    be identical for all elements $i$ of the `pNaluSliceEntries`
    member of the [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure included
    in the `pNext` chain of `pEncodeInfo`
    , except for element index $i$ equal to
    `intraRefreshH264SliceIndex`, if `intraRefreshH264SliceIndex` is
    defined
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, the `pNext`
    chain of `pEncodeInfo` includes a
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure, and
    `pEncodeInfo`->referenceSlotCount is greater than zero, then
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
    must not be `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, the `pNext`
    chain of `pEncodeInfo` includes a
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure, and
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
    is not `NULL`, then each element of the `RefPicList0` and
    `RefPicList1` array members of the
    `StdVideoEncodeH264ReferenceListsInfo` structure pointed to by
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
    must either be `STD_VIDEO_H264_NO_REFERENCE_PICTURE` or must equal
    the `slotIndex` member of one of the elements of
    `pEncodeInfo`->pReferenceSlots
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, the `pNext`
    chain of `pEncodeInfo` includes a
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md) structure, and
    `pEncodeInfo`->referenceSlotCount is greater than zero, then the
    `slotIndex` member of each element of
    `pEncodeInfo`->pReferenceSlots must equal one of the elements of
    the `RefPicList0` or `RefPicList1` array members of the
    `StdVideoEncodeH264ReferenceListsInfo` structure pointed to by
    [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`maxPPictureL0ReferenceCount`
    is zero, as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)
    for the video profile the bound video session was created with, then
    `h264PictureType` and each element of `h264L0PictureTypes` and
    `h264L1PictureTypes` must not be `STD_VIDEO_H264_PICTURE_TYPE_P`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`maxBPictureL0ReferenceCount`
    and [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`maxL1ReferenceCount`
    are both zero, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, then `h264PictureType` and
    each element of `h264L0PictureTypes` and `h264L1PictureTypes`
    must not be `STD_VIDEO_H264_PICTURE_TYPE_B`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_B_FRAME_IN_L0_LIST_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then each element of
    `h264L0PictureTypes` must not be `STD_VIDEO_H264_PICTURE_TYPE_B`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H264_CAPABILITY_B_FRAME_IN_L1_LIST_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then each element of
    `h264L1PictureTypes` must not be `STD_VIDEO_H264_PICTURE_TYPE_B`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the `pNext`
    chain of `pEncodeInfo` must include a
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH265VideoParameterSet` entry with
    `vps_video_parameter_set_id` matching
    `StdVideoEncodeH265PictureInfo`::`sps_video_parameter_set_id`
    that is provided in the `pStdPictureInfo` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH265SequenceParameterSet` entry with
    `sps_video_parameter_set_id` and `sps_seq_parameter_set_id`
    matching
    `StdVideoEncodeH265PictureInfo`::`sps_video_parameter_set_id` and
    `StdVideoEncodeH265PictureInfo`::`pps_seq_parameter_set_id`,
    respectively, that are provided in the `pStdPictureInfo` member of
    the [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the bound video
    session parameters object must contain a
    `StdVideoH265PictureParameterSet` entry with
    `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, and
    `pps_pic_parameter_set_id` matching
    `StdVideoEncodeH265PictureInfo`::`sps_video_parameter_set_id`,
    `StdVideoEncodeH265PictureInfo`::`pps_seq_parameter_set_id`, and
    `StdVideoEncodeH265PictureInfo`::`pps_pic_parameter_set_id`,
    respectively, that are provided in the `pStdPictureInfo` member of
    the [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    `pNext` chain of `pEncodeInfo`->pSetupReferenceSlot must
    include a [VkVideoEncodeH265DpbSlotInfoKHR](VkVideoEncodeH265DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the `pNext`
    chain of each element of `pEncodeInfo`->pReferenceSlots must
    include a [VkVideoEncodeH265DpbSlotInfoKHR](VkVideoEncodeH265DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is not
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then
    [VkVideoEncodeH265NaluSliceSegmentInfoKHR](VkVideoEncodeH265NaluSliceSegmentInfoKHR.md)::`constantQp` must
    be zero for each element of the `pNaluSliceSegmentEntries` member of
    the [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then
    [VkVideoEncodeH265NaluSliceSegmentInfoKHR](VkVideoEncodeH265NaluSliceSegmentInfoKHR.md)::`constantQp` must
    be between [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`minQp` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxQp`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, for each element of the
    `pNaluSliceSegmentEntries` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_PER_SLICE_SEGMENT_CONSTANT_QP_BIT_KHR`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with, then
    [VkVideoEncodeH265NaluSliceSegmentInfoKHR](VkVideoEncodeH265NaluSliceSegmentInfoKHR.md)::`constantQp` must
    have the same value for each element of the
    `pNaluSliceSegmentEntries` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the
    `naluSliceSegmentEntryCount` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must be less than or equal to
    `minCodingBlockExtent`.width multiplied by
    `minCodingBlockExtent`.height
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_ROW_UNALIGNED_SLICE_SEGMENT_BIT_KHR`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with, then the
    `naluSliceSegmentEntryCount` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must be less than or equal to
    `minCodingBlockExtent`.height
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and with an
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes) other than
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, and
    [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md)::`partitionIndependentIntraRefreshRegions`
    is `VK_FALSE`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, then the
    `naluSliceSegmentEntryCount` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must equal `1`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and with the
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes)
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    and `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, then the
    `naluSliceSegmentEntryCount` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must equal
    `VkVideoEncodeIntraRefreshInfoKHR`::`intraRefreshCycleDuration`
  * 
    If `intraRefreshH265SliceSegmentIndex` is defined, then
    `pNaluSliceSegmentEntries`[`intraRefreshH265SliceSegmentIndex`].`pStdSliceSegmentHeader`->slice_type
    must be `STD_VIDEO_H265_SLICE_TYPE_I` in the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and with the
    [intra refresh mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-intra-refresh-modes)
    `VK_VIDEO_ENCODE_INTRA_REFRESH_MODE_PER_PICTURE_PARTITION_BIT_KHR`,
    `pEncodeInfo`->flags includes
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`, and
    [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md)::`nonRectangularIntraRefreshRegions`
    is `VK_FALSE`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, then the
    `naluSliceSegmentEntryCount` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must be less than or equal to
    `minCodingBlockExtent`.height
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`,
    `h265PictureType` is `STD_VIDEO_H265_PICTURE_TYPE_B`, and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_B_PICTURE_INTRA_REFRESH_BIT_KHR`,
    then `pEncodeInfo`->flags must not include
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile, does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_DIFFERENT_SLICE_SEGMENT_TYPE_BIT_KHR`,
    then
    `pNaluSliceSegmentEntries`[$i$].`pStdSliceSegmentHeader`->slice_type
    must be identical for all elements $i$ of the
    `pNaluSliceSegmentEntries` member of the
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
    , except for element index $i$ equal to
    `intraRefreshH265SliceSegmentIndex`, if
    `intraRefreshH265SliceSegmentIndex` is defined
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, the `pNext`
    chain of `pEncodeInfo` includes a
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure, and
    `pEncodeInfo`->referenceSlotCount is greater than zero, then
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
    must not be `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, the `pNext`
    chain of `pEncodeInfo` includes a
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure, and
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
    is not `NULL`, then each element of the `RefPicList0` and
    `RefPicList1` array members of the
    `StdVideoEncodeH265ReferenceListsInfo` structure pointed to by
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
    must either be `STD_VIDEO_H265_NO_REFERENCE_PICTURE` or must equal
    the `slotIndex` member of one of the elements of
    `pEncodeInfo`->pReferenceSlots
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, the `pNext`
    chain of `pEncodeInfo` includes a
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md) structure, and
    `pEncodeInfo`->referenceSlotCount is greater than zero, then the
    `slotIndex` member of each element of
    `pEncodeInfo`->pReferenceSlots must equal one of the elements of
    the `RefPicList0` or `RefPicList1` array members of the
    `StdVideoEncodeH265ReferenceListsInfo` structure pointed to by
    [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md)::`pStdPictureInfo`->pRefLists
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxPPictureL0ReferenceCount`
    is zero, as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)
    for the video profile the bound video session was created with, then
    `h265PictureType` and each element of `h265L0PictureTypes` and
    `h265L1PictureTypes` must not be `STD_VIDEO_H265_PICTURE_TYPE_P`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxBPictureL0ReferenceCount`
    and [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxL1ReferenceCount`
    are both zero, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, then `h265PictureType` and
    each element of `h265L0PictureTypes` and `h265L1PictureTypes`
    must not be `STD_VIDEO_H265_PICTURE_TYPE_B`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_B_FRAME_IN_L0_LIST_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then each element of
    `h265L0PictureTypes` must not be `STD_VIDEO_H265_PICTURE_TYPE_B`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_H265_CAPABILITY_B_FRAME_IN_L1_LIST_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then each element of
    `h265L1PictureTypes` must not be `STD_VIDEO_H265_PICTURE_TYPE_B`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the `pNext`
    chain of `pEncodeInfo` must include a
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    `pNext` chain of `pEncodeInfo`->pSetupReferenceSlot must
    include a [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the `pNext`
    chain of each element of `pEncodeInfo`->pReferenceSlots must
    include a [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md) structure
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is not
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then the
    `constantQIndex` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` must
    be zero
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, then the
    `constantQIndex` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` must
    be between [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`minQIndex` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxQIndex`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_AV1_CAPABILITY_FRAME_SIZE_OVERRIDE_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo`->flags.frame_size_override_flag
    must be zero for the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure
    included in the `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_AV1_CAPABILITY_FRAME_SIZE_OVERRIDE_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then
    `pEncodeInfo`->srcPictureResource.codedExtent.width must equal
    $`StdVideoAV1SequenceHeader`::`max_frame_width_minus_1` {plus}
    1$ of the [active AV1 sequence
    header](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-active-sequence-header)
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_AV1_CAPABILITY_FRAME_SIZE_OVERRIDE_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then
    `pEncodeInfo`->srcPictureResource.codedExtent.height must equal
    $`StdVideoAV1SequenceHeader`::`max_frame_height_minus_1`
    {plus} 1$ of the [active AV1 sequence
    header](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-active-sequence-header)
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`flags` does not include
    `VK_VIDEO_ENCODE_AV1_CAPABILITY_MOTION_VECTOR_SCALING_BIT_KHR`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with, then for each element
    $i$ of `pEncodeInfo`->pReferenceSlots
    `pEncodeInfo`->pReferenceSlots[i].`pPictureResource`->codedExtent
    must match `pEncodeInfo`->srcPictureResource.codedExtent
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` is
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_INTRA_ONLY_KHR`, then
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo`->frame_type
    must be `STD_VIDEO_AV1_FRAME_TYPE_KEY` or
    `STD_VIDEO_AV1_FRAME_TYPE_INTRA_ONLY`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    `pStdPictureInfo`->frame_type for the `pStdPictureInfo` member
    of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is
    `STD_VIDEO_AV1_FRAME_TYPE_KEY` or
    `STD_VIDEO_AV1_FRAME_TYPE_INTRA_ONLY`, then
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`predictionMode` must be
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_INTRA_ONLY_KHR`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxSingleReferenceCount` is
    zero, as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for
    the video profile the bound video session was created with, then the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` must
    not be `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_SINGLE_REFERENCE_KHR`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` is
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_SINGLE_REFERENCE_KHR`, then
    there must be at least one non-negative element of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`referenceNameSlotIndices`
    with element index $i$ that does not equal
    `cdfOnlyReferenceIndex` and for which bit index $i$ is set in
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`singleReferenceNameMask`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxUnidirectionalCompoundReferenceCount`
    is zero, as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)
    for the video profile the bound video session was created with, then the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` must
    not be
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_UNIDIRECTIONAL_COMPOUND_KHR`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` is
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_UNIDIRECTIONAL_COMPOUND_KHR`,
    then there must be at least two non-negative elements of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`referenceNameSlotIndices`
    with element indices $i$ and $j$ where $(i,j) {elem}
    {(0,1),(0,2),(0,3),(4,6)}$, such that neither element equals
    `cdfOnlyReferenceIndex` and for which bit indices $i$ and
    $j$ are set in
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`unidirectionalCompoundReferenceNameMask`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxBidirectionalCompoundReferenceCount`
    is zero, as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)
    for the video profile the bound video session was created with, then the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` must
    not be
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_BIDIRECTIONAL_COMPOUND_KHR`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` is
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_BIDIRECTIONAL_COMPOUND_KHR`,
    then there must be at least two non-negative elements of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`referenceNameSlotIndices`
    with element indices $i {elem} {0,1,2,3}$ and $j {elem}
    {4,5,6}$, respectively, such that neither element equals
    `cdfOnlyReferenceIndex`, and for which bit indices $i$ and
    $j$ are set in
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`bidirectionalCompoundReferenceNameMask`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, the
    `predictionMode` member of the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)
    structure included in the `pNext` chain of `pEncodeInfo` is
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_UNIDIRECTIONAL_COMPOUND_KHR` or
    `VK_VIDEO_ENCODE_AV1_PREDICTION_MODE_BIDIRECTIONAL_COMPOUND_KHR`,
    and [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`flags`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    bound video session was created with, does not include
    `VK_VIDEO_ENCODE_AV1_CAPABILITY_COMPOUND_PREDICTION_INTRA_REFRESH_BIT_KHR`,
    then `pEncodeInfo`->flags must not include
    `VK_VIDEO_ENCODE_INTRA_REFRESH_BIT_KHR`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then each element of
    the `referenceNameSlotIndices` array member of the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must either be negative or must
    equal the `slotIndex` member of one of the elements of
    `pEncodeInfo`->pReferenceSlots
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the
    `slotIndex` member of each element of
    `pEncodeInfo`->pReferenceSlots must equal one of the elements of
    the `referenceNameSlotIndices` array member of the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    `pExtensionHeader`->temporal_id must be less than
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxTemporalLayerCount`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    `pExtensionHeader`->spatial_id must be less than
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxSpatialLayerCount`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and
    `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, then the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md)::`pStdReferenceInfo` for the
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`->pSetupReferenceSlot and the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must both be `NULL` or not
    `NULL`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`,
    `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, and the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md)::`pStdReferenceInfo` for the
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`->pSetupReferenceSlot is not
    `NULL`, then `pExtensionHeader`->temporal_id must equal
    `pStdPictureInfo`->pExtensionHeader->temporal_id in the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`,
    `pEncodeInfo`->pSetupReferenceSlot is not `NULL`, and the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md)::`pStdReferenceInfo` for the
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`->pSetupReferenceSlot is not
    `NULL`, then `pExtensionHeader`->spatial_id must equal
    `pStdPictureInfo`->pExtensionHeader->spatial_id in the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md)::`pStdReferenceInfo` for any of
    the [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md) structures included in the
    `pNext` chain of any element of `pEncodeInfo`->pReferenceSlots
    is not `NULL`, then `pExtensionHeader`->temporal_id must be less
    than [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxTemporalLayerCount`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pExtensionHeader` member of
    [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md)::`pStdReferenceInfo` for any of
    the [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md) structures included in the
    `pNext` chain of any element of `pEncodeInfo`->pReferenceSlots
    is not `NULL`, then `pExtensionHeader`->spatial_id must be less
    than [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxSpatialLayerCount`,
    as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the
    video profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pTileInfo` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    `pTileInfo`->TileCols must be greater than `0`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pTileInfo` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    `pTileInfo`->TileRows must be greater than `0`
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pTileInfo` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    `pTileInfo`->TileCols must be less than or equal to
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxTiles`.width, as returned
    by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
    the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pTileInfo` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    `pTileInfo`->TileRows must be less than or equal to
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxTiles`.height, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pTileInfo` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    ${lceil}`pEncodeInfo`->srcPictureResource.codedExtent.width /
    `pTileInfo`->TileCols{rceil}$ must be between
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`minTileSize`.width and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxTileSize`.width,
    inclusive, as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)
    for the video profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR` and the
    `pTileInfo` member of
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo` for the
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` is not `NULL`, then
    ${lceil}`pEncodeInfo`->srcPictureResource.codedExtent.height /
    `pTileInfo`->TileRows{rceil}$ must be between
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`minTileSize`.height and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxTileSize`.height,
    inclusive, as returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)
    for the video profile the bound video session was created with
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo`->flags.segmentation_enabled
    for the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must be zero
  * 
    If the bound video session was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then
    [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md)::`pStdPictureInfo`->pSegmentation
    for the [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md) structure included in the
    `pNext` chain of `pEncodeInfo` must be `NULL`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pEncodeInfo` must be a valid pointer to a valid [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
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
|Primary|Outside|Inside|VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Action
```

### Conditional Rendering
vkCmdEncodeVideoKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_video_encode_queue, [VkCommandBuffer](VkCommandBuffer.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdEncodeVideoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeAV1DpbSlotInfoKHR](VkVideoEncodeAV1DpbSlotInfoKHR.md), [VkVideoEncodeAV1PictureInfoKHR](VkVideoEncodeAV1PictureInfoKHR.md), [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH264DpbSlotInfoKHR](VkVideoEncodeH264DpbSlotInfoKHR.md), [VkVideoEncodeH264NaluSliceInfoKHR](VkVideoEncodeH264NaluSliceInfoKHR.md), [VkVideoEncodeH264PictureInfoKHR](VkVideoEncodeH264PictureInfoKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeH265DpbSlotInfoKHR](VkVideoEncodeH265DpbSlotInfoKHR.md), [VkVideoEncodeH265NaluSliceSegmentInfoKHR](VkVideoEncodeH265NaluSliceSegmentInfoKHR.md), [VkVideoEncodeH265PictureInfoKHR](VkVideoEncodeH265PictureInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [VkVideoEncodeIntraRefreshCapabilitiesKHR](VkVideoEncodeIntraRefreshCapabilitiesKHR.md), [VkVideoEncodeQuantizationMapInfoKHR](VkVideoEncodeQuantizationMapInfoKHR.md), [VkVideoInlineQueryInfoKHR](VkVideoInlineQueryInfoKHR.md), [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
