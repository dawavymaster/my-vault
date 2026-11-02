---
title: "vkGetEncodedVideoSessionParametersKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# vkGetEncodedVideoSessionParametersKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetEncodedVideoSessionParametersKHR - Get encoded parameter sets from a video session parameters object

## C Specification

Encoded parameter data can be retrieved from a video session parameters
object created with a video encode operation using the command:

```c
VkResult vkGetEncodedVideoSessionParametersKHR(
    VkDevice                                    device,
    const VkVideoEncodeSessionParametersGetInfoKHR* pVideoSessionParametersInfo,
    VkVideoEncodeSessionParametersFeedbackInfoKHR* pFeedbackInfo,
    size_t*                                     pDataSize,
    void*                                       pData);
```

## Parameters

  * `device` is the logical device that owns the video session
    parameters object.
  * `pVideoSessionParametersInfo` is a pointer to a
    [VkVideoEncodeSessionParametersGetInfoKHR](VkVideoEncodeSessionParametersGetInfoKHR.md) structure specifying the
    parameters of the encoded parameter data to retrieve.
  * `pFeedbackInfo` is either `NULL` or a pointer to a
    [VkVideoEncodeSessionParametersFeedbackInfoKHR](VkVideoEncodeSessionParametersFeedbackInfoKHR.md) structure in which
    feedback about the requested parameter data is returned.
  * `pDataSize` is a pointer to a `size_t` value related to the
    amount of encode parameter data returned, as described below.
  * `pData` is either `NULL` or a pointer to a buffer to write the
    encoded parameter data to.

## Description

If `pData` is `NULL`, then the size of the encoded parameter data, in
bytes, that can be retrieved is returned in `pDataSize`.
Otherwise, `pDataSize` must point to a variable set by the application
to the size of the buffer, in bytes, pointed to by `pData`, and on
return the variable is overwritten with the number of bytes actually written
to `pData`.
If `pDataSize` is less than the size of the encoded parameter data that
can be retrieved, then no data will be written to `pData`, zero will be
written to `pDataSize`, and `VK_INCOMPLETE` will be returned instead
of `VK_SUCCESS`, to indicate that no encoded parameter data was
returned.

If `pFeedbackInfo` is not `NULL` then the members of the
[VkVideoEncodeSessionParametersFeedbackInfoKHR](VkVideoEncodeSessionParametersFeedbackInfoKHR.md) structure and any
additional structures included in its `pNext` chain that are applicable
to the video session parameters object specified in
`pVideoSessionParametersInfo`->videoSessionParameters will be filled
with feedback about the requested parameter data on all successful calls to
this command.

**NOTE**
This includes the cases when `pData` is `NULL` or when
`VK_INCOMPLETE` is returned by the command, and enables the application
to determine whether the implementation [overrode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-overrides) any of
the requested video session parameters without actually needing to retrieve
the encoded parameter data itself.

**NOTE**
This query does not behave consistently with the behavior described in
[Opaque Binary Data Results](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-binaryresults), for historical
reasons.

If the amount of data available is larger than the passed `pDataSize`,
the query returns a `VK_INCOMPLETE` success status instead of a
`VK_ERROR_NOT_ENOUGH_SPACE_KHR` error status, and writes zero to
`pDataSize`.

### Valid Usage
  * 
    `pVideoSessionParametersInfo`->videoSessionParameters must have
    been created with an encode operation
  * 
    If `pVideoSessionParametersInfo`->videoSessionParameters was created
    with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the `pNext`
    chain of `pVideoSessionParametersInfo` must include a
    [VkVideoEncodeH264SessionParametersGetInfoKHR](VkVideoEncodeH264SessionParametersGetInfoKHR.md) structure
  * 
    If `pVideoSessionParametersInfo`->videoSessionParameters was created
    with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then for the
    [VkVideoEncodeH264SessionParametersGetInfoKHR](VkVideoEncodeH264SessionParametersGetInfoKHR.md) structure included in
    the `pNext` chain of `pVideoSessionParametersInfo`, if its
    `writeStdSPS` member is `VK_TRUE`, then
    `pVideoSessionParametersInfo`->videoSessionParameters must contain
    a `StdVideoH264SequenceParameterSet` entry with
    `seq_parameter_set_id` matching
    [VkVideoEncodeH264SessionParametersGetInfoKHR](VkVideoEncodeH264SessionParametersGetInfoKHR.md)::`stdSPSId`
  * 
    If `pVideoSessionParametersInfo`->videoSessionParameters was created
    with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then for the
    [VkVideoEncodeH264SessionParametersGetInfoKHR](VkVideoEncodeH264SessionParametersGetInfoKHR.md) structure included in
    the `pNext` chain of `pVideoSessionParametersInfo`, if its
    `writeStdPPS` member is `VK_TRUE`, then
    `pVideoSessionParametersInfo`->videoSessionParameters must contain
    a `StdVideoH264PictureParameterSet` entry with
    `seq_parameter_set_id` and `pic_parameter_set_id` matching
    [VkVideoEncodeH264SessionParametersGetInfoKHR](VkVideoEncodeH264SessionParametersGetInfoKHR.md)::`stdSPSId` and
    [VkVideoEncodeH264SessionParametersGetInfoKHR](VkVideoEncodeH264SessionParametersGetInfoKHR.md)::`stdPPSId`,
    respectively
  * 
    If `pVideoSessionParametersInfo`->videoSessionParameters was created
    with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the `pNext`
    chain of `pVideoSessionParametersInfo` must include a
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md) structure
  * 
    If `pVideoSessionParametersInfo`->videoSessionParameters was created
    with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then for the
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md) structure included in
    the `pNext` chain of `pVideoSessionParametersInfo`, if its
    `writeStdVPS` member is `VK_TRUE`, then
    `pVideoSessionParametersInfo`->videoSessionParameters must contain
    a `StdVideoH265VideoParameterSet` entry with
    `vps_video_parameter_set_id` matching
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md)::`stdVPSId`
  * 
    If `pVideoSessionParametersInfo`->videoSessionParameters was created
    with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then for the
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md) structure included in
    the `pNext` chain of `pVideoSessionParametersInfo`, if its
    `writeStdSPS` member is `VK_TRUE`, then
    `pVideoSessionParametersInfo`->videoSessionParameters must contain
    a `StdVideoH265SequenceParameterSet` entry with
    `sps_video_parameter_set_id` and `sps_seq_parameter_set_id`
    matching
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md)::`stdVPSId` and
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md)::`stdSPSId`,
    respectively
  * 
    If `pVideoSessionParametersInfo`->videoSessionParameters was created
    with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then for the
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md) structure included in
    the `pNext` chain of `pVideoSessionParametersInfo`, if its
    `writeStdPPS` member is `VK_TRUE`, then
    `pVideoSessionParametersInfo`->videoSessionParameters must contain
    a `StdVideoH265PictureParameterSet` entry with
    `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, and
    `pps_pic_parameter_set_id` matching
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md)::`stdVPSId`,
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md)::`stdSPSId`, and
    [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md)::`stdPPSId`,
    respectively

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pVideoSessionParametersInfo` must be a valid pointer to a valid [VkVideoEncodeSessionParametersGetInfoKHR](VkVideoEncodeSessionParametersGetInfoKHR.md) structure
*  If `pFeedbackInfo` is not `NULL`, `pFeedbackInfo` must be a valid pointer to a [VkVideoEncodeSessionParametersFeedbackInfoKHR](VkVideoEncodeSessionParametersFeedbackInfoKHR.md) structure
*  `pDataSize` must be a valid pointer to a `size_t` value
*  If the value referenced by `pDataSize` is not `0`, and `pData` is not `NULL`, `pData` must be a valid pointer to an array of `pDataSize` bytes

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_video_encode_queue, `VkDevice`, [VkVideoEncodeSessionParametersFeedbackInfoKHR](VkVideoEncodeSessionParametersFeedbackInfoKHR.md), [VkVideoEncodeSessionParametersGetInfoKHR](VkVideoEncodeSessionParametersGetInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetEncodedVideoSessionParametersKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkVideoEncodeH264SessionParametersGetInfoKHR](VkVideoEncodeH264SessionParametersGetInfoKHR.md), [VkVideoEncodeH265SessionParametersGetInfoKHR](VkVideoEncodeH265SessionParametersGetInfoKHR.md), [VkVideoEncodeSessionParametersFeedbackInfoKHR](VkVideoEncodeSessionParametersFeedbackInfoKHR.md), [VkVideoEncodeSessionParametersGetInfoKHR](VkVideoEncodeSessionParametersGetInfoKHR.md).
