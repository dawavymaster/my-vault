---
title: "vkGetDisplayPlaneCapabilities2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetDisplayPlaneCapabilities2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDisplayPlaneCapabilities2KHR - Query capabilities of a mode and plane combination

## C Specification

To query the capabilities of a given mode and plane combination, call:

```c
VkResult vkGetDisplayPlaneCapabilities2KHR(
    VkPhysicalDevice                            physicalDevice,
    const VkDisplayPlaneInfo2KHR*               pDisplayPlaneInfo,
    VkDisplayPlaneCapabilities2KHR*             pCapabilities);
```

## Parameters

  * `physicalDevice` is the physical device associated with
    `pDisplayPlaneInfo`.
  * `pDisplayPlaneInfo` is a pointer to a [VkDisplayPlaneInfo2KHR](VkDisplayPlaneInfo2KHR.md)
    structure describing the plane and mode.
  * `pCapabilities` is a pointer to a
    `VkDisplayPlaneCapabilities2KHR` structure in which the capabilities
    are returned.

## Description

`vkGetDisplayPlaneCapabilities2KHR` behaves similarly to
[vkGetDisplayPlaneCapabilitiesKHR](vkGetDisplayPlaneCapabilitiesKHR.md), with the ability to specify extended
inputs via chained input structures, and to return extended information via
chained output structures.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pDisplayPlaneInfo` must be a valid pointer to a valid [VkDisplayPlaneInfo2KHR](VkDisplayPlaneInfo2KHR.md) structure
*  `pCapabilities` must be a valid pointer to a `VkDisplayPlaneCapabilities2KHR` structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_get_display_properties2, `VkDisplayPlaneCapabilities2KHR`, [VkDisplayPlaneInfo2KHR](VkDisplayPlaneInfo2KHR.md), [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDisplayPlaneCapabilities2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDisplayPlaneInfo2KHR](VkDisplayPlaneInfo2KHR.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkGetDisplayPlaneCapabilitiesKHR](vkGetDisplayPlaneCapabilitiesKHR.md).
