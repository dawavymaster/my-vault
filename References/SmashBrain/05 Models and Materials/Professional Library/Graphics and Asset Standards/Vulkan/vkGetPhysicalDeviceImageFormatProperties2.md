---
title: "vkGetPhysicalDeviceImageFormatProperties2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceImageFormatProperties2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetPhysicalDeviceImageFormatProperties2 - Lists physical device's image format capabilities

## C Specification

To query additional capabilities specific to image types, call:

```c
VkResult vkGetPhysicalDeviceImageFormatProperties2(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceImageFormatInfo2*     pImageFormatInfo,
    VkImageFormatProperties2*                   pImageFormatProperties);
```

```c
VkResult vkGetPhysicalDeviceImageFormatProperties2KHR(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceImageFormatInfo2*     pImageFormatInfo,
    VkImageFormatProperties2*                   pImageFormatProperties);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    image capabilities.
  * `pImageFormatInfo` is a pointer to a
    [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) structure describing the
    parameters that would be consumed by `vkCreateImage`.
  * `pImageFormatProperties` is a pointer to a
    [VkImageFormatProperties2](VkImageFormatProperties2.md) structure in which capabilities are
    returned.

## Description

`vkGetPhysicalDeviceImageFormatProperties2` behaves similarly to
[vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md), with the ability to return
extended information in a `pNext` chain of output structures.

If the `pNext` chain of `pImageFormatInfo` includes a
[VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md) structure with a `profileCount` member
greater than `0`, then this command returns format capabilities specific to
image types used in conjunction with the specified [video
profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles).
In this case, this command will return one of the
[video-profile-specific error codes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-error-codes) if any of
the profiles specified via [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)::`pProfiles`
are not supported.
Furthermore, if [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`usage` includes
any image usage flag not supported by the specified video profiles, then
this command returns `VK_ERROR_IMAGE_USAGE_NOT_SUPPORTED_KHR`.

If the [`hostImageCopy`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-hostImageCopy) feature is supported,
and:

    * `pImageFormatInfo`->usage includes `VK_IMAGE_USAGE_SAMPLED_BIT`
    * `pImageFormatInfo`->flags does not include any of
     `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`,
     `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`, or
     `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`
    * The `pNext` chain of `pImageFormatInfo` does not include a
     [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md) structure with non-zero
     `handleType`
    * `pImageFormatInfo`->tiling is not
     `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`

Then the result of calls to `vkGetPhysicalDeviceImageFormatProperties2`
with identical parameters except for the inclusion of
`VK_IMAGE_USAGE_HOST_TRANSFER_BIT` in `pImageFormatInfo`->usage
must be identical.

### Valid Usage
  * 
    If the `pNext` chain of `pImageFormatProperties` includes a
    [VkAndroidHardwareBufferUsageANDROID](VkAndroidHardwareBufferUsageANDROID.md) structure, the `pNext`
    chain of `pImageFormatInfo` must include a
    [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md) structure with
    `handleType` set to
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
  * 
    If the `pNext` chain of `pImageFormatProperties` includes a
    [VkHostImageCopyDevicePerformanceQuery](VkHostImageCopyDevicePerformanceQuery.md) structure,
    `pImageFormatInfo`->usage must contain
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT`

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pImageFormatInfo` must be a valid pointer to a valid [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) structure
*  `pImageFormatProperties` must be a valid pointer to a [VkImageFormatProperties2](VkImageFormatProperties2.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_FORMAT_NOT_SUPPORTED`
* `VK_ERROR_IMAGE_USAGE_NOT_SUPPORTED_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`
* `VK_ERROR_VIDEO_PICTURE_LAYOUT_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_CODEC_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_FORMAT_NOT_SUPPORTED_KHR`
* `VK_ERROR_VIDEO_PROFILE_OPERATION_NOT_SUPPORTED_KHR`

## See Also

reflink:VK_KHR_get_physical_device_properties2, reflink:VK_VERSION_1_1, [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceImageFormatProperties2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferUsageANDROID](VkAndroidHardwareBufferUsageANDROID.md), [VkHostImageCopyDevicePerformanceQuery](VkHostImageCopyDevicePerformanceQuery.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkResult](VkResult.md), [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md).
