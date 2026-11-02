---
title: "vkUpdateVideoSessionParametersKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkUpdateVideoSessionParametersKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkUpdateVideoSessionParametersKHR - Update video session parameters object

## C Specification

To update a video session parameters object with new parameters, call:

```c
VkResult vkUpdateVideoSessionParametersKHR(
    VkDevice                                    device,
    VkVideoSessionParametersKHR                 videoSessionParameters,
    const VkVideoSessionParametersUpdateInfoKHR* pUpdateInfo);
```

## Parameters

  * `device` is the logical device that updates the video session
    parameters.
  * `videoSessionParameters` is the video session parameters object to
    update.
  * `pUpdateInfo` is a pointer to a
    `VkVideoSessionParametersUpdateInfoKHR` structure specifying the
    parameter update information.

## Description

After a successful call to this command, the
[update sequence counter](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-parameters) of
`videoSessionParameters` is changed to the value specified in
`pUpdateInfo`->updateSequenceCount.

**NOTE**
As each update issued to a video session parameters object needs to specify
the next available update sequence count value, concurrent updates of the
same video session parameters object are inherently disallowed.
However, recording video coding operations to command buffers referring to
parameters previously added to the video session parameters object is
allowed, even if there is a concurrent update in progress adding some new
entries to the object.

If `videoSessionParameters` was created with the video codec operation
`VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and the
`pUpdateInfo`->pNext chain includes a
[VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md) structure, then this
command adds the following parameter entries to
`videoSessionParameters`:

  * The [H.264 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-sps) entries specified in
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md)::`pStdSPSs`.
  * The [H.264 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-pps) entries specified in
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md)::`pStdPPSs`.

If `videoSessionParameters` was created with the video codec operation
`VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and the
`pUpdateInfo`->pNext chain includes a
[VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md) structure, then this
command adds the following parameter entries to
`videoSessionParameters`:

  * The [H.265 VPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-vps) entries specified in
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md)::`pStdVPSs`.
  * The [H.265 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-sps) entries specified in
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md)::`pStdSPSs`.
  * The [H.265 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-pps) entries specified in
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md)::`pStdPPSs`.

If `videoSessionParameters` was created with the video codec operation
`VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and the
`pUpdateInfo`->pNext chain includes a
[VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md) structure, then this
command adds the following parameter entries to
`videoSessionParameters`:

  * The [H.264 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-sps) entries specified in
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md)::`pStdSPSs`.
  * The [H.264 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-pps) entries specified in
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md)::`pStdPPSs`.

If `videoSessionParameters` was created with the video codec operation
`VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the
`pUpdateInfo`->pNext chain includes a
[VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure, then this
command adds the following parameter entries to
`videoSessionParameters`:

  * The [H.265 VPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-vps) entries specified in
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdVPSs`.
  * The [H.265 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-sps) entries specified in
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdSPSs`.
  * The [H.265 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-pps) entries specified in
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdPPSs`.

In case of video session parameters objects created with a video encode
operation, implementations may return the
`VK_ERROR_INVALID_VIDEO_STD_PARAMETERS_KHR` error if any of the
specified Video Std parameters do not adhere to the syntactic or semantic
requirements of the used video compression standard, or if values derived
from parameters according to the rules defined by the used video compression
standard do not adhere to the capabilities of the video compression standard
or the implementation.

**NOTE**
Applications should not rely on the
`VK_ERROR_INVALID_VIDEO_STD_PARAMETERS_KHR` error being returned by any
command as a means to verify Video Std parameters, as implementations are
not required to report the error in any specific set of cases.

### Valid Usage
  * 
    `pUpdateInfo`->updateSequenceCount must equal the current
    [update sequence counter](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-parameters) of
    `videoSessionParameters` plus one
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH264SequenceParameterSet` entry with
    `seq_parameter_set_id` matching any of the elements of
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md)::`pStdSPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the
    number of `StdVideoH264SequenceParameterSet` entries already stored
    in it plus the value of the `stdSPSCount` member of the
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md)::`maxStdSPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH264PictureParameterSet` entry with both
    `seq_parameter_set_id` and `pic_parameter_set_id` matching any
    of the elements of
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md)::`pStdPPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the
    number of `StdVideoH264PictureParameterSet` entries already stored in
    it plus the value of the `stdPPSCount` member of the
    [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md)::`maxStdPPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH265VideoParameterSet` entry with
    `vps_video_parameter_set_id` matching any of the elements of
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md)::`pStdVPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the
    number of `StdVideoH265VideoParameterSet` entries already stored in
    it plus the value of the `stdVPSCount` member of the
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md)::`maxStdVPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH265SequenceParameterSet` entry with both
    `sps_video_parameter_set_id` and `sps_seq_parameter_set_id`
    matching any of the elements of
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md)::`pStdSPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the
    number of `StdVideoH265SequenceParameterSet` entries already stored
    in it plus the value of the `stdSPSCount` member of the
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md)::`maxStdSPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH265PictureParameterSet` entry with
    `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, and
    `pps_pic_parameter_set_id` all matching any of the elements of
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md)::`pStdPPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the
    number of `StdVideoH265PictureParameterSet` entries already stored in
    it plus the value of the `stdPPSCount` member of the
    [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md)::`maxStdPPSCount`
    `videoSessionParameters` was created with
  * 
    `videoSessionParameters` must not have been created with the video
    codec operation `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH264SequenceParameterSet` entry with
    `seq_parameter_set_id` matching any of the elements of
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md)::`pStdSPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the
    number of `StdVideoH264SequenceParameterSet` entries already stored
    in it plus the value of the `stdSPSCount` member of the
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md)::`maxStdSPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH264PictureParameterSet` entry with both
    `seq_parameter_set_id` and `pic_parameter_set_id` matching any
    of the elements of
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md)::`pStdPPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the
    number of `StdVideoH264PictureParameterSet` entries already stored in
    it plus the value of the `stdPPSCount` member of the
    [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md)::`maxStdPPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH265VideoParameterSet` entry with
    `vps_video_parameter_set_id` matching any of the elements of
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdVPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the
    number of `StdVideoH265VideoParameterSet` entries already stored in
    it plus the value of the `stdVPSCount` member of the
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md)::`maxStdVPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH265SequenceParameterSet` entry with both
    `sps_video_parameter_set_id` and `sps_seq_parameter_set_id`
    matching any of the elements of
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdSPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the
    number of `StdVideoH265SequenceParameterSet` entries already stored
    in it plus the value of the `stdSPSCount` member of the
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md)::`maxStdSPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure, then
    `videoSessionParameters` must not already contain a
    `StdVideoH265PictureParameterSet` entry with
    `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, and
    `pps_pic_parameter_set_id` all matching any of the elements of
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdPPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the
    number of `StdVideoH265PictureParameterSet` entries already stored in
    it plus the value of the `stdPPSCount` member of the
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure included in
    the `pUpdateInfo`->pNext chain must be less than or equal to the
    [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md)::`maxStdPPSCount`
    `videoSessionParameters` was created with
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure, then
    `num_tile_columns_minus1` must be less than
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxTiles`.width, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile `videoSessionParameters` was created with, for each element
    of [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdPPSs`
  * 
    If `videoSessionParameters` was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR` and the
    `pNext` chain of `pUpdateInfo` includes a
    [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md) structure, then
    `num_tile_rows_minus1` must be less than
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxTiles`.height, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile `videoSessionParameters` was created with, for each element
    of [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md)::`pStdPPSs`
  * 
    `videoSessionParameters` must not have been created with the video
    codec operation `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `videoSessionParameters` must be a valid `VkVideoSessionParametersKHR` handle
*  `pUpdateInfo` must be a valid pointer to a valid `VkVideoSessionParametersUpdateInfoKHR` structure
*  `videoSessionParameters` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_VIDEO_STD_PARAMETERS_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_video_queue, `VkDevice`, `VkVideoSessionParametersKHR`, `VkVideoSessionParametersUpdateInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkUpdateVideoSessionParametersKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkVideoDecodeH264SessionParametersAddInfoKHR](VkVideoDecodeH264SessionParametersAddInfoKHR.md), [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md), [VkVideoDecodeH265SessionParametersAddInfoKHR](VkVideoDecodeH265SessionParametersAddInfoKHR.md), [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md), [VkVideoEncodeH264SessionParametersAddInfoKHR](VkVideoEncodeH264SessionParametersAddInfoKHR.md), [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeH265SessionParametersAddInfoKHR](VkVideoEncodeH265SessionParametersAddInfoKHR.md), [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
