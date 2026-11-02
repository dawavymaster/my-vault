---
title: "VkVideoSessionParametersCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoSessionParametersCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoSessionParametersCreateInfoKHR - Structure specifying parameters of a newly created video session parameters object

## C Specification

The `VkVideoSessionParametersCreateInfoKHR` structure is defined as:

```c
typedef struct VkVideoSessionParametersCreateInfoKHR {
    VkStructureType                           sType;
    const void*                               pNext;
    VkVideoSessionParametersCreateFlagsKHR    flags;
    VkVideoSessionParametersKHR               videoSessionParametersTemplate;
    VkVideoSessionKHR                         videoSession;
} VkVideoSessionParametersCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of
    `VkVideoSessionParametersCreateFlagBitsKHR` specifying create flags.
  * `videoSessionParametersTemplate` is `VK_NULL_HANDLE` or a valid
    handle to a `VkVideoSessionParametersKHR` object used as a template
    for constructing the new video session parameters object.
  * `videoSession` is the video session object against which the video
    session parameters object is going to be created.

## Description

Limiting values are defined below that are referenced by the relevant valid
usage statements of this structure.

  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then let
    `StdVideoH264SequenceParameterSet spsAddList[]` be the list of
    [H.264 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-sps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH264SequenceParameterSet` entries specified in
     `pParametersAddInfo`->pStdSPSs are added to `spsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH264SequenceParameterSet` entry stored in it with
     `seq_parameter_set_id` not matching any of the entries already in
     `spsAddList` is added to `spsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then let
    `StdVideoH264PictureParameterSet ppsAddList[]` be the list of
    [H.264 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-pps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH264PictureParameterSet` entries specified in
     `pParametersAddInfo`->pStdPPSs are added to `ppsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH264PictureParameterSet` entry stored in it with
     `seq_parameter_set_id` or `pic_parameter_set_id` not matching
     any of the entries already in `ppsAddList` is added to
     `ppsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then let
    `StdVideoH265VideoParameterSet vpsAddList[]` be the list of
    [H.265 VPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-vps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH265VideoParameterSet` entries specified in
     `pParametersAddInfo`->pStdVPSs are added to `vpsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH265VideoParameterSet` entry stored in it with
     `vps_video_parameter_set_id` not matching any of the entries
     already in `vpsAddList` is added to `vpsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then let
    `StdVideoH265SequenceParameterSet spsAddList[]` be the list of
    [H.265 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-sps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH265SequenceParameterSet` entries specified in
     `pParametersAddInfo`->pStdSPSs are added to `spsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH265SequenceParameterSet` entry stored in it with
     `sps_video_parameter_set_id` or `sps_seq_parameter_set_id` not
     matching any of the entries already in `spsAddList` is added to
     `spsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then let
    `StdVideoH265PictureParameterSet ppsAddList[]` be the list of
    [H.265 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h265-pps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH265PictureParameterSet` entries specified in
     `pParametersAddInfo`->pStdPPSs are added to `ppsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH265PictureParameterSet` entry stored in it with
     `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, or
     `pps_pic_parameter_set_id` not matching any of the entries already
     in `ppsAddList` is added to `ppsAddList`.
  * If `videoSession` was created with an encode operation, then let
    `uint32_t qualityLevel` be the [video encode
    quality level](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quality-level) of the created video session parameters object, defined
    as follows:
    * If the `pNext` chain of this structure includes a
     [VkVideoEncodeQualityLevelInfoKHR](VkVideoEncodeQualityLevelInfoKHR.md) structure, then
     `qualityLevel` is equal to
     [VkVideoEncodeQualityLevelInfoKHR](VkVideoEncodeQualityLevelInfoKHR.md)::`qualityLevel`.
    * Otherwise `qualityLevel` is `0`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then let
    `StdVideoH264SequenceParameterSet spsAddList[]` be the list of
    [H.264 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-sps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH264SequenceParameterSet` entries specified in
     `pParametersAddInfo`->pStdSPSs are added to `spsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH264SequenceParameterSet` entry stored in it with
     `seq_parameter_set_id` not matching any of the entries already in
     `spsAddList` is added to `spsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then let
    `StdVideoH264PictureParameterSet ppsAddList[]` be the list of
    [H.264 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-pps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH264PictureParameterSet` entries specified in
     `pParametersAddInfo`->pStdPPSs are added to `ppsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH264PictureParameterSet` entry stored in it with
     `seq_parameter_set_id` or `pic_parameter_set_id` not matching
     any of the entries already in `ppsAddList` is added to
     `ppsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then let
    `StdVideoH265VideoParameterSet vpsAddList[]` be the list of
    [H.265 VPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-vps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH265VideoParameterSet` entries specified in
     `pParametersAddInfo`->pStdVPSs are added to `vpsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH265VideoParameterSet` entry stored in it with
     `vps_video_parameter_set_id` not matching any of the entries
     already in `vpsAddList` is added to `vpsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then let
    `StdVideoH265SequenceParameterSet spsAddList[]` be the list of
    [H.265 SPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-sps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH265SequenceParameterSet` entries specified in
     `pParametersAddInfo`->pStdSPSs are added to `spsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH265SequenceParameterSet` entry stored in it with
     `sps_video_parameter_set_id` or `sps_seq_parameter_set_id` not
     matching any of the entries already in `spsAddList` is added to
     `spsAddList`.
  * If `videoSession` was created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then let
    `StdVideoH265PictureParameterSet ppsAddList[]` be the list of
    [H.265 PPS](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-pps) entries to add to the created video
    session parameters object, defined as follows:
    * If the `pParametersAddInfo` member of the
     [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md) structure
     provided in the `pNext` chain is not `NULL`, then the set of
     `StdVideoH265PictureParameterSet` entries specified in
     `pParametersAddInfo`->pStdPPSs are added to `ppsAddList`;
    * If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`,
     then each `StdVideoH265PictureParameterSet` entry stored in it with
     `sps_video_parameter_set_id`, `pps_seq_parameter_set_id`, or
     `pps_pic_parameter_set_id` not matching any of the entries already
     in `ppsAddList` is added to `ppsAddList`.

### Valid Usage
  * 
    If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE`, it
    must have been created against `videoSession`
  * 
    If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE` and
    `videoSession` was created with an encode operation, then
    `qualityLevel` must equal the [video encode
    quality](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quality-level) level `videoSessionParametersTemplate` was created with
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`,
    then `videoSession` must have been created with
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
    or `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_EMPHASIS_MAP_BIT_KHR`
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`,
    then the `pNext` chain must include a
    `VkVideoEncodeQuantizationMapSessionParametersCreateInfoKHR`
    structure
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`
    and `videoSession` was created with
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`,
    then the [list of video format
    properties](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#supported-video-format-properties) supported for the image usage flag
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` must
    have an element for which
    [VkVideoFormatQuantizationMapPropertiesKHR](VkVideoFormatQuantizationMapPropertiesKHR.md)::`quantizationMapTexelSize`
    equals the `quantizationMapTexelSize` member of the
    `VkVideoEncodeQuantizationMapSessionParametersCreateInfoKHR`
    structure included in the `pNext` chain
  * 
    If `flags` includes
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`
    and `videoSession` was created with
    `VK_VIDEO_SESSION_CREATE_ALLOW_ENCODE_EMPHASIS_MAP_BIT_KHR`, then
    the [list of video format
    properties](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#supported-video-format-properties) supported for the image usage flag
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` must have an
    element for which
    [VkVideoFormatQuantizationMapPropertiesKHR](VkVideoFormatQuantizationMapPropertiesKHR.md)::`quantizationMapTexelSize`
    equals the `quantizationMapTexelSize` member of the
    `VkVideoEncodeQuantizationMapSessionParametersCreateInfoKHR`
    structure included in the `pNext` chain
  * 
    If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE` and
    `flags` includes
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`,
    then `videoSessionParametersTemplate` must have been created with
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`
  * 
    If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE` and
    `flags` includes
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`,
    then `videoSessionParametersTemplate` must have been created with
    the same [quantization map texel
    size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-map-texel-size) as the one specified in the `quantizationMapTexelSize` member
    of the `VkVideoEncodeQuantizationMapSessionParametersCreateInfoKHR`
    structure included in the `pNext` chain
  * 
    If `videoSessionParametersTemplate` is not `VK_NULL_HANDLE` and
    `flags` does not include
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`,
    then `videoSessionParametersTemplate` must have been created
    without
    `VK_VIDEO_SESSION_PARAMETERS_CREATE_QUANTIZATION_MAP_COMPATIBLE_BIT_KHR`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the `pNext`
    chain must include a
    [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md) structure
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the number of
    elements of `spsAddList` must be less than or equal to the
    `maxStdSPSCount` specified in the
    [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the number of
    elements of `ppsAddList` must be less than or equal to the
    `maxStdPPSCount` specified in the
    [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the `pNext`
    chain must include a
    [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md) structure
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the number of
    elements of `vpsAddList` must be less than or equal to the
    `maxStdVPSCount` specified in the
    [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the number of
    elements of `spsAddList` must be less than or equal to the
    `maxStdSPSCount` specified in the
    [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the number of
    elements of `ppsAddList` must be less than or equal to the
    `maxStdPPSCount` specified in the
    [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    `videoSession` must not have been created with the codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then
    `videoSessionParametersTemplate` must be `VK_NULL_HANDLE`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then the `pNext`
    chain must include a
    [VkVideoDecodeAV1SessionParametersCreateInfoKHR](VkVideoDecodeAV1SessionParametersCreateInfoKHR.md) structure
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the `pNext`
    chain must include a
    [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md) structure
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the number of
    elements of `spsAddList` must be less than or equal to the
    `maxStdSPSCount` specified in the
    [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the number of
    elements of `ppsAddList` must be less than or equal to the
    `maxStdPPSCount` specified in the
    [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the `pNext`
    chain must include a
    [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md) structure
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the number of
    elements of `vpsAddList` must be less than or equal to the
    `maxStdVPSCount` specified in the
    [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the number of
    elements of `spsAddList` must be less than or equal to the
    `maxStdSPSCount` specified in the
    [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the number of
    elements of `ppsAddList` must be less than or equal to the
    `maxStdPPSCount` specified in the
    [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then
    `num_tile_columns_minus1` must be less than
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxTiles`.width, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile `videoSession` was created with, for each element of
    `ppsAddList`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then
    `num_tile_rows_minus1` must be less than
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`maxTiles`.height, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile `videoSession` was created with, for each element of
    `ppsAddList`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then
    `videoSessionParametersTemplate` must be `VK_NULL_HANDLE`
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the `pNext`
    chain must include a
    [VkVideoEncodeAV1SessionParametersCreateInfoKHR](VkVideoEncodeAV1SessionParametersCreateInfoKHR.md) structure
  * 
    If `videoSession` was created with the video codec operation
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the
    `stdOperatingPointCount` member of the
    [VkVideoEncodeAV1SessionParametersCreateInfoKHR](VkVideoEncodeAV1SessionParametersCreateInfoKHR.md) structure included
    in the `pNext` chain must be less than or equal to
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`maxOperatingPoints`, as
    returned by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video
    profile `videoSession` was created with

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_SESSION_PARAMETERS_CREATE_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkVideoDecodeAV1SessionParametersCreateInfoKHR](VkVideoDecodeAV1SessionParametersCreateInfoKHR.md), [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md), [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md), [VkVideoEncodeAV1SessionParametersCreateInfoKHR](VkVideoEncodeAV1SessionParametersCreateInfoKHR.md), [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md), [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md), [VkVideoEncodeQualityLevelInfoKHR](VkVideoEncodeQualityLevelInfoKHR.md), or `VkVideoEncodeQuantizationMapSessionParametersCreateInfoKHR`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkVideoSessionParametersCreateFlagBitsKHR` values
*  If `videoSessionParametersTemplate` is not dlink:VK_NULL_HANDLE, `videoSessionParametersTemplate` must be a valid `VkVideoSessionParametersKHR` handle
*  `videoSession` must be a valid `VkVideoSessionKHR` handle
*  Both of `videoSession`, and `videoSessionParametersTemplate` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_video_queue, [VkStructureType](VkStructureType.md), `VkVideoSessionKHR`, tlink:VkVideoSessionParametersCreateFlagsKHR, `VkVideoSessionParametersKHR`, [vkCreateVideoSessionParametersKHR](vkCreateVideoSessionParametersKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoSessionParametersCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeAV1SessionParametersCreateInfoKHR](VkVideoDecodeAV1SessionParametersCreateInfoKHR.md), [VkVideoDecodeH264SessionParametersCreateInfoKHR](VkVideoDecodeH264SessionParametersCreateInfoKHR.md), [VkVideoDecodeH265SessionParametersCreateInfoKHR](VkVideoDecodeH265SessionParametersCreateInfoKHR.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeAV1SessionParametersCreateInfoKHR](VkVideoEncodeAV1SessionParametersCreateInfoKHR.md), [VkVideoEncodeH264SessionParametersCreateInfoKHR](VkVideoEncodeH264SessionParametersCreateInfoKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeH265SessionParametersCreateInfoKHR](VkVideoEncodeH265SessionParametersCreateInfoKHR.md), [VkVideoEncodeQualityLevelInfoKHR](VkVideoEncodeQualityLevelInfoKHR.md), [VkVideoFormatQuantizationMapPropertiesKHR](VkVideoFormatQuantizationMapPropertiesKHR.md), [vkCreateVideoSessionParametersKHR](vkCreateVideoSessionParametersKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
