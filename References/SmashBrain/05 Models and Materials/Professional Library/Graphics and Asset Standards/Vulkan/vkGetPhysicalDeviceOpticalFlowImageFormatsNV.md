---
title: "vkGetPhysicalDeviceOpticalFlowImageFormatsNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceOpticalFlowImageFormatsNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_NV_optical_flow/optical_flow.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceOpticalFlowImageFormatsNV - Query image formats for optical flow

## C Specification

To enumerate the supported image formats for a specific optical flow usage,
call:

```c
VkResult vkGetPhysicalDeviceOpticalFlowImageFormatsNV(
    VkPhysicalDevice                            physicalDevice,
    const VkOpticalFlowImageFormatInfoNV*       pOpticalFlowImageFormatInfo,
    uint32_t*                                   pFormatCount,
    VkOpticalFlowImageFormatPropertiesNV*       pImageFormatProperties);
```

## Parameters

  * `physicalDevice` is the physical device being queried.
  * 
    `pOpticalFlowImageFormatInfo` is a pointer to a
    `VkOpticalFlowImageFormatInfoNV` structure specifying the optical
    flow usage for which information is returned.
  *  `pFormatCount` is a
    pointer to an integer related to the number of optical flow properties
    available or queried, as described below.
  * 
    `pImageFormatProperties` is a pointer to an array of
    `VkOpticalFlowImageFormatPropertiesNV` structures in which supported
    formats and image parameters are returned.

## Description

If `pImageFormatProperties` is `NULL`, then the number of optical flow
properties supported for the given `physicalDevice` is returned in
`pFormatCount`.
Otherwise, `pFormatCount` must point to a variable set by the
application to the number of elements in the `pImageFormatProperties`
array, and on return the variable is overwritten with the number of values
actually written to `pImageFormatProperties`.
If the value of `pFormatCount` is less than the number of optical flow
properties supported, at most `pFormatCount` values will be written to
`pImageFormatProperties`, and `VK_INCOMPLETE` will be returned
instead of `VK_SUCCESS`, to indicate that not all the available values
were returned.

Before creating an image to be used as an optical flow frame, obtain the
supported image creation parameters by querying with
[vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md) and
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) using one of the reported
formats and adding `VkOpticalFlowImageFormatInfoNV` to the `pNext`
chain of [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md).

When querying the parameters with
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) for images used for optical
flow operations, the `VkOpticalFlowImageFormatInfoNV`::`usage` field
must contain one or more of the bits defined in
`VkOpticalFlowUsageFlagBitsNV`.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pOpticalFlowImageFormatInfo` must be a valid pointer to a valid `VkOpticalFlowImageFormatInfoNV` structure
*  `pFormatCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pFormatCount` is not `0`, and `pImageFormatProperties` is not `NULL`, `pImageFormatProperties` must be a valid pointer to an array of `pFormatCount` `VkOpticalFlowImageFormatPropertiesNV` structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_EXTENSION_NOT_PRESENT`
* `VK_ERROR_FORMAT_NOT_SUPPORTED`
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

**NOTE**
`VK_FORMAT_B8G8R8A8_UNORM`, `VK_FORMAT_R8_UNORM` and
`VK_FORMAT_G8_B8R8_2PLANE_420_UNORM` are initially supported for images
with [optical flow usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-usage)
`VK_OPTICAL_FLOW_USAGE_INPUT_BIT_NV`.

`VK_FORMAT_R16G16_SFIXED5_NV` is initially supported for images with
[optical flow usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-usage)
`VK_OPTICAL_FLOW_USAGE_OUTPUT_BIT_NV`,
`VK_OPTICAL_FLOW_USAGE_HINT_BIT_NV` and
`VK_OPTICAL_FLOW_USAGE_GLOBAL_FLOW_BIT_NV`.

`VK_FORMAT_R8_UINT` and `VK_FORMAT_R32_UINT` are initially supported
for images with [optical flow usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-usage)
`VK_OPTICAL_FLOW_USAGE_COST_BIT_NV`.
It is recommended to use `VK_FORMAT_R8_UINT` because of the lower
bandwidth.

## See Also

reflink:VK_NV_optical_flow, `VkOpticalFlowImageFormatInfoNV`, `VkOpticalFlowImageFormatPropertiesNV`, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceOpticalFlowImageFormatsNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkResult](VkResult.md), [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
