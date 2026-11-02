---
title: "vkAcquireXlibDisplayEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkAcquireXlibDisplayEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkAcquireXlibDisplayEXT - Acquire access to a VkDisplayKHR using Xlib

## C Specification

To acquire permission to directly access a display in Vulkan from an X11
server, call:

```c
VkResult vkAcquireXlibDisplayEXT(
    VkPhysicalDevice                            physicalDevice,
    Display*                                    dpy,
    VkDisplayKHR                                display);
```

## Parameters

  * `physicalDevice` is the physical device the display is on.
  * `dpy` is a connection to the X11 server that currently owns
    `display`.
  * `display` is the display the caller wishes to control in Vulkan.

## Description

All permissions necessary to control the display are granted to the Vulkan
instance associated with `physicalDevice` until the display is released
or the X11 connection specified by `dpy` is terminated.
Permission to access the display may be temporarily revoked during periods
when the X11 server from which control was acquired itself loses access to
`display`.
During such periods, operations which require access to the display must
fail with an appropriate error code.
If the X11 server associated with `dpy` does not own `display`, or
if permission to access it has already been acquired by another entity, the
call must return the error code `VK_ERROR_INITIALIZATION_FAILED`.

**NOTE**
One example of when an X11 server loses access to a display is when it loses
ownership of its virtual terminal.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `dpy` must be a valid pointer to a `Display` value
*  `display` must be a valid `VkDisplayKHR` handle
*  `display` must have been created, allocated, or retrieved from `physicalDevice`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_acquire_xlib_display, `VkDisplayKHR`, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkAcquireXlibDisplayEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).
