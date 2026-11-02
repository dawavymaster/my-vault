---
title: "vkGetPhysicalDeviceVideoCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceVideoCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceVideoCapabilitiesKHR - Query video coding capabilities

## C Specification

To query video coding capabilities for a specific video profile, call:

```c
VkResult vkGetPhysicalDeviceVideoCapabilitiesKHR(
    VkPhysicalDevice                            physicalDevice,
    const VkVideoProfileInfoKHR*                pVideoProfile,
    VkVideoCapabilitiesKHR*                     pCapabilities);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    video decode or encode capabilities.
  * `pVideoProfile` is a pointer to a [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)
    structure.
  * `pCapabilities` is a pointer to a [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)
    structure in which the capabilities are returned.

## Description

If the [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) described by `pVideoProfile` is
supported by the implementation, then this command returns `VK_SUCCESS`
and `pCapabilities` is filled with the capabilities supported with the
specified video profile.
Otherwise, one of the [video-profile-specific
error codes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-error-codes) is returned.

### Valid Usage
  * 
    If `pVideoProfile`->videoCodecOperation specifies a decode
    operation, then the `pNext` chain of `pCapabilities` must
    include a `VkVideoDecodeCapabilitiesKHR` structure
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR`, then the `pNext`
    chain of `pCapabilities` must include a
    [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md) structure
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_DECODE_H265_BIT_KHR`, then the `pNext`
    chain of `pCapabilities` must include a
    [VkVideoDecodeH265CapabilitiesKHR](VkVideoDecodeH265CapabilitiesKHR.md) structure
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_DECODE_VP9_BIT_KHR`, then the `pNext`
    chain of `pCapabilities` must include a
    `VkVideoDecodeVP9CapabilitiesKHR` structure
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_DECODE_AV1_BIT_KHR`, then the `pNext`
    chain of `pCapabilities` must include a
    `VkVideoDecodeAV1CapabilitiesKHR` structure
  * 
    If `pVideoProfile`->videoCodecOperation specifies an encode
    operation, then the `pNext` chain of `pCapabilities` must
    include a [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md) structure
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, then the `pNext`
    chain of `pCapabilities` must include a
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md) structure
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, then the `pNext`
    chain of `pCapabilities` must include a
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md) structure
  * 
    If `pVideoProfile`->videoCodecOperation is
    `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, then the `pNext`
    chain of `pCapabilities` must include a
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md) structure
  * 
    If the `pNext` chain of `pVideoProfile` includes a
    `VkVideoEncodeProfileRgbConversionInfoVALVE` structure, then the
    [`videoEncodeRgbConversion`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-videoEncodeRgbConversion)
    feature must be supported

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pVideoProfile` must be a valid pointer to a valid [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure
*  `pCapabilities` must be a valid pointer to a [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`
* `VK_ERROR_VIDEO_PICTURE_LAYOUT_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_CODEC_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_FORMAT_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_OPERATION_NOT_SUPPORTED_KHR`

## See Also

reflink:VK_KHR_video_queue, [VkPhysicalDevice](VkPhysicalDevice.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceVideoCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoDecodeH264CapabilitiesKHR](VkVideoDecodeH264CapabilitiesKHR.md), [VkVideoDecodeH265CapabilitiesKHR](VkVideoDecodeH265CapabilitiesKHR.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md).
