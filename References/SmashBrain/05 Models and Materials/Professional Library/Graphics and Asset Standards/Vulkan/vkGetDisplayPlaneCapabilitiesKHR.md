---
title: "vkGetDisplayPlaneCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetDisplayPlaneCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDisplayPlaneCapabilitiesKHR - Query capabilities of a mode and plane combination

## C Specification

Applications that wish to present directly to a display must select which
layer, or "`plane`" of the display they wish to target, and a mode to use
with the display.
Each display supports at least one plane.
The capabilities of a given mode and plane combination are determined by
calling:

```c
VkResult vkGetDisplayPlaneCapabilitiesKHR(
    VkPhysicalDevice                            physicalDevice,
    VkDisplayModeKHR                            mode,
    uint32_t                                    planeIndex,
    VkDisplayPlaneCapabilitiesKHR*              pCapabilities);
```

## Parameters

  * `physicalDevice` is the physical device associated with the display
    specified by `mode`.
  * `mode` is the display mode the application intends to program when
    using the specified plane.
    Note this parameter also implicitly specifies a display.
  * `planeIndex` is the plane which the application intends to use with
    the display, and is less than the number of display planes supported by
    the device.
  * `pCapabilities` is a pointer to a
    [VkDisplayPlaneCapabilitiesKHR](VkDisplayPlaneCapabilitiesKHR.md) structure in which the capabilities
    are returned.

## Description

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `mode` must be a valid `VkDisplayModeKHR` handle
*  `pCapabilities` must be a valid pointer to a [VkDisplayPlaneCapabilitiesKHR](VkDisplayPlaneCapabilitiesKHR.md) structure
*  `mode` must have been created, allocated, or retrieved from `physicalDevice`

### {externsynctitle}
* {externsyncprefix} `mode` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_display, `VkDisplayModeKHR`, [VkDisplayPlaneCapabilitiesKHR](VkDisplayPlaneCapabilitiesKHR.md), [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDisplayPlaneCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDisplayPlaneCapabilitiesKHR](VkDisplayPlaneCapabilitiesKHR.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).
