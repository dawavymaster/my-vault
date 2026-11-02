---
title: "vkGetPhysicalDeviceToolProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceToolProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetPhysicalDeviceToolProperties - Reports properties of tools active on the specified physical device

## C Specification

Information about tools providing debugging, profiling, or similar services,
active for a given physical device, can be obtained by calling:

```c
VkResult vkGetPhysicalDeviceToolProperties(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pToolCount,
    VkPhysicalDeviceToolProperties*             pToolProperties);
```

```c
VkResult vkGetPhysicalDeviceToolPropertiesEXT(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pToolCount,
    VkPhysicalDeviceToolProperties*             pToolProperties);
```

## Parameters

  * `physicalDevice` is the handle to the physical device to query for
    active tools.
  * `pToolCount` is a pointer to an integer describing the number of
    tools active on `physicalDevice`.
  * `pToolProperties` is either `NULL` or a pointer to an array of
    [VkPhysicalDeviceToolProperties](VkPhysicalDeviceToolProperties.md) structures.

## Description

If `pToolProperties` is `NULL`, then the number of tools currently
active on `physicalDevice` is returned in `pToolCount`.
Otherwise, `pToolCount` must point to a variable set by the application
to the number of elements in the `pToolProperties` array, and on return
the variable is overwritten with the number of structures actually written
to `pToolProperties`.
If `pToolCount` is less than the number of currently active tools, at
most `pToolCount` structures will be written.

The count and properties of active tools may change in response to events
outside the scope of the specification.
An application should assume these properties might change at any given
time.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pToolCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pToolCount` is not `0`, and `pToolProperties` is not `NULL`, `pToolProperties` must be a valid pointer to an array of `pToolCount` [VkPhysicalDeviceToolProperties](VkPhysicalDeviceToolProperties.md) structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_tooling_info, reflink:VK_VERSION_1_3, [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceToolProperties](VkPhysicalDeviceToolProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceToolProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceToolProperties](VkPhysicalDeviceToolProperties.md), [VkResult](VkResult.md).
