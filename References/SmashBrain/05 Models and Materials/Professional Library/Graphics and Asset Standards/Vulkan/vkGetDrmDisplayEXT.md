---
title: "vkGetDrmDisplayEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetDrmDisplayEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDrmDisplayEXT - Query the VkDisplayKHR corresponding to a DRM connector ID

## C Specification

Before acquiring a display from the DRM interface, the caller may want to
select a specific `VkDisplayKHR` handle by identifying it using a
`connectorId`.
To do so, call:

```c
VkResult vkGetDrmDisplayEXT(
    VkPhysicalDevice                            physicalDevice,
    int32_t                                     drmFd,
    uint32_t                                    connectorId,
    VkDisplayKHR*                               display);
```

## Parameters

  * `physicalDevice` is the physical device to query the display from.
  * `drmFd` is the DRM primary file descriptor.
  * `connectorId` is the identifier of the specified DRM connector.
  * `pDisplay` is a pointer to a `VkDisplayKHR` handle where the
    display is returned.

## Description

If there is no `VkDisplayKHR` corresponding to the `connectorId` on
the `physicalDevice`, the returned `display` will be
dlink:VK_NULL_HANDLE.
The provided `drmFd` must correspond to the one owned by the
`physicalDevice`.
If not, the error code `VK_ERROR_UNKNOWN` will be returned.
Mast{wj}er permissions are not required, because the file descriptor is just
used for information gathering purposes.
The given `connectorId` must be a resource owned by the provided
`drmFd`.
If not, the error code `VK_ERROR_UNKNOWN` will be returned.
If any error is encountered during the identification of the display, the
call must return the error code `VK_ERROR_INITIALIZATION_FAILED`.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `display` must be a valid pointer to a `VkDisplayKHR` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_acquire_drm_display, `VkDisplayKHR`, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDrmDisplayEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).
