---
title: "VkVideoProfileInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoProfileInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoProfileInfoKHR - Structure specifying a video profile

## C Specification

The `VkVideoProfileInfoKHR` structure is defined as follows:

```c
typedef struct VkVideoProfileInfoKHR {
    VkStructureType                     sType;
    const void*                         pNext;
    VkVideoCodecOperationFlagBitsKHR    videoCodecOperation;
    VkVideoChromaSubsamplingFlagsKHR    chromaSubsampling;
    VkVideoComponentBitDepthFlagsKHR    lumaBitDepth;
    VkVideoComponentBitDepthFlagsKHR    chromaBitDepth;
} VkVideoProfileInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `videoCodecOperation` is a `VkVideoCodecOperationFlagBitsKHR`
    value specifying a video codec operation.
  * `chromaSubsampling` is a bitmask of
    [VkVideoChromaSubsamplingFlagBitsKHR](VkVideoChromaSubsamplingFlagBitsKHR.md) specifying video chroma
    subsampling information.
  * `lumaBitDepth` is a bitmask of
    `VkVideoComponentBitDepthFlagBitsKHR` specifying video luma bit
    depth information.
  * `chromaBitDepth` is a bitmask of
    `VkVideoComponentBitDepthFlagBitsKHR` specifying video chroma bit
    depth information.

## Description

Video profiles are provided as input to video capability queries such as
[vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) or
[vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md), as well as when creating
resources to be used by video coding operations such as images, buffers,
query pools, and video sessions.

The full description of a video profile is specified by an instance of this
structure, and the codec-specific and auxiliary structures provided in its
`pNext` chain.

When this structure is specified as an input parameter to
[vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md), or through the
`pProfiles` member of a [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure in the
`pNext` chain of the input parameter of a query command such as
[vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) or
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), the following error codes
indicate specific causes of the failure of the query operation:

  * `VK_ERROR_VIDEO_PICTURE_LAYOUT_NOT_SUPPORTED_KHR` specifies that the
    requested video picture layout
    (e.g. through the `pictureLayout` member of a
    [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md) structure included in the
    `pNext` chain of `VkVideoProfileInfoKHR`)
    is not supported.
  * `VK_ERROR_VIDEO_PROFILE_OPERATION_NOT_SUPPORTED_KHR` specifies that
    a video profile operation specified by `videoCodecOperation` is not
    supported.
  * `VK_ERROR_VIDEO_PROFILE_FORMAT_NOT_SUPPORTED_KHR` specifies that
    video format parameters specified by `chromaSubsampling`,
    `lumaBitDepth`, or `chromaBitDepth` are not supported.
  * `VK_ERROR_VIDEO_PROFILE_CODEC_NOT_SUPPORTED_KHR` specifies that the
    codec-specific parameters corresponding to the video codec operation are
    not supported.

### Valid Usage
  * 
    `chromaSubsampling` must have a single bit set
  * 
    `lumaBitDepth` must have a single bit set
  * 
    If `chromaSubsampling` is not
    `VK_VIDEO_CHROMA_SUBSAMPLING_MONOCHROME_BIT_KHR`, then
    `chromaBitDepth` must have a single bit set
  * 
    If `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the `pNext`
    chain must include a [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md) structure
  * 
    If `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the `pNext`
    chain must include a `VkVideoDecodeH265ProfileInfoKHR` structure
  * 
    If `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the `pNext`
    chain must include a `VkVideoDecodeVP9ProfileInfoKHR` structure
  * 
    If `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then the `pNext`
    chain must include a [VkVideoDecodeAV1ProfileInfoKHR](VkVideoDecodeAV1ProfileInfoKHR.md) structure
  * 
    If `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the `pNext`
    chain must include a [VkVideoEncodeH264ProfileInfoKHR](VkVideoEncodeH264ProfileInfoKHR.md) structure
  * 
    If `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the `pNext`
    chain must include a `VkVideoEncodeH265ProfileInfoKHR` structure
  * 
    If `videoCodecOperation` is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the `pNext`
    chain must include a `VkVideoEncodeAV1ProfileInfoKHR` structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_PROFILE_INFO_KHR`
*  `videoCodecOperation` must be a valid `VkVideoCodecOperationFlagBitsKHR` value
*  `chromaSubsampling` must be a valid combination of [VkVideoChromaSubsamplingFlagBitsKHR](VkVideoChromaSubsamplingFlagBitsKHR.md) values
*  `lumaBitDepth` must be a valid combination of `VkVideoComponentBitDepthFlagBitsKHR` values
*  If `chromaBitDepth` is not `0`, `chromaBitDepth` must be a valid combination of `VkVideoComponentBitDepthFlagBitsKHR` values

### Structure Chaining
Extends the structure::
  * [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md)

## See Also

reflink:VK_KHR_video_queue, `VkPhysicalDeviceVideoEncodeQualityLevelInfoKHR`, [VkStructureType](VkStructureType.md), tlink:VkVideoChromaSubsamplingFlagsKHR, `VkVideoCodecOperationFlagBitsKHR`, tlink:VkVideoComponentBitDepthFlagsKHR, [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoProfileInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVideoChromaSubsamplingFlagBitsKHR](VkVideoChromaSubsamplingFlagBitsKHR.md), [VkVideoDecodeAV1ProfileInfoKHR](VkVideoDecodeAV1ProfileInfoKHR.md), [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md), [VkVideoEncodeH264ProfileInfoKHR](VkVideoEncodeH264ProfileInfoKHR.md), [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md), [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md).
