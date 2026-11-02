---
title: "vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM - Query image formats for data graph optical flow

## C Specification

To enumerate the supported image formats for a specific data graph optical
flow usage, call:

```c
VkResult vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM(
    VkPhysicalDevice                            physicalDevice,
    uint32_t                                    queueFamilyIndex,
    const VkQueueFamilyDataGraphPropertiesARM*  pQueueFamilyDataGraphProperties,
    const VkDataGraphOpticalFlowImageFormatInfoARM* pOpticalFlowImageFormatInfo,
    uint32_t*                                   pFormatCount,
    VkDataGraphOpticalFlowImageFormatPropertiesARM* pImageFormatProperties);
```

## Parameters

  * `physicalDevice` is the physical device being queried.
  * `queueFamilyIndex` is the index of the queue family being queried.
  * `pQueueFamilyDataGraphProperties` is a pointer to a
    `VkQueueFamilyDataGraphPropertiesARM` structure that selects the
    processing engine and operation set for which the properties are
    queried.
  * `pOpticalFlowImageFormatInfo` is a pointer to a
    `VkDataGraphOpticalFlowImageFormatInfoARM` structure specifying the
    optical flow usage for which information is returned.
  * `pFormatCount` is a pointer to an integer related to the number of
    optical flow properties available or queried, as described below.
  * `pImageFormatProperties` is a pointer to an array of
    `VkDataGraphOpticalFlowImageFormatPropertiesARM` structures in which
    supported formats and image parameters are returned.

## Description

If `pImageFormatProperties` is `NULL`, then the number of optical flow
properties supported for the given `physicalDevice` is returned in
`pFormatCount`.
Otherwise, `pFormatCount` must point to a variable set by the user to
the number of elements in the `pImageFormatProperties` array, and on
return the variable is overwritten with the number of values actually
written to `pImageFormatProperties`.
If the value of `pFormatCount` is less than the number of optical flow
properties supported, at most `pFormatCount` values will be written to
`pImageFormatProperties`, and `VK_INCOMPLETE` will be returned
instead of `VK_SUCCESS`, to indicate that not all the available values
were returned.
Before creating an image to be used as an optical flow image, obtain the
supported image creation parameters by querying with
[vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md) and
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) using one of the reported
formats and adding `VkDataGraphOpticalFlowImageFormatInfoARM` to the
`pNext` chain of [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md).
When querying the parameters with
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) for images used for optical
flow operations, the
`VkDataGraphOpticalFlowImageFormatInfoARM`::`usage` field should
contain one or more of the bits defined in
`VkDataGraphOpticalFlowImageUsageFlagBitsARM`.

### Valid Usage
  * 
    `pQueueFamilyDataGraphProperties` must point to a structure whose
    `operation` member has its `name` member equal to `OpticalFlow`

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pQueueFamilyDataGraphProperties` must be a valid pointer to a valid `VkQueueFamilyDataGraphPropertiesARM` structure
*  `pOpticalFlowImageFormatInfo` must be a valid pointer to a valid `VkDataGraphOpticalFlowImageFormatInfoARM` structure
*  `pFormatCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pFormatCount` is not `0`, and `pImageFormatProperties` is not `NULL`, `pImageFormatProperties` must be a valid pointer to an array of `pFormatCount` `VkDataGraphOpticalFlowImageFormatPropertiesARM` structures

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
`VK_FORMAT_B8G8R8A8_UNORM`, `VK_FORMAT_R8G8B8A8_UNORM`,
`VK_FORMAT_R8G8B8_UNORM`, `VK_FORMAT_B8G8R8_UNORM`,
`VK_FORMAT_R8_UNORM`, and `VK_FORMAT_B10G11R11_UFLOAT_PACK32` are
initially supported for images with [optical flow
usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-usageARM) `VK_DATA_GRAPH_OPTICAL_FLOW_IMAGE_USAGE_INPUT_BIT_ARM`.

`VK_FORMAT_R16G16_SFLOAT` is initially supported for images with
[optical flow usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-usageARM)
`VK_DATA_GRAPH_OPTICAL_FLOW_IMAGE_USAGE_OUTPUT_BIT_ARM` and
`VK_DATA_GRAPH_OPTICAL_FLOW_IMAGE_USAGE_HINT_BIT_ARM`.

`VK_FORMAT_R16_UINT` is initially supported for images with
[optical flow usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-usageARM)
`VK_DATA_GRAPH_OPTICAL_FLOW_IMAGE_USAGE_COST_BIT_ARM`.

## See Also

reflink:VK_ARM_data_graph_optical_flow, `VkDataGraphOpticalFlowImageFormatInfoARM`, `VkDataGraphOpticalFlowImageFormatPropertiesARM`, [VkPhysicalDevice](VkPhysicalDevice.md), `VkQueueFamilyDataGraphPropertiesARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkResult](VkResult.md), [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
