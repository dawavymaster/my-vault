---
title: "vkGetPhysicalDeviceFormatProperties2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceFormatProperties2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetPhysicalDeviceFormatProperties2 - Lists physical device's format capabilities

## C Specification

To query supported format features which are properties of the physical
device, call:

```c
void vkGetPhysicalDeviceFormatProperties2(
    VkPhysicalDevice                            physicalDevice,
    VkFormat                                    format,
    VkFormatProperties2*                        pFormatProperties);
```

```c
void vkGetPhysicalDeviceFormatProperties2KHR(
    VkPhysicalDevice                            physicalDevice,
    VkFormat                                    format,
    VkFormatProperties2*                        pFormatProperties);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    format properties.
  * `format` is the format whose properties are queried.
  * `pFormatProperties` is a pointer to a `VkFormatProperties2`
    structure in which physical device properties for `format` are
    returned.

## Description

`vkGetPhysicalDeviceFormatProperties2` behaves similarly to
`vkGetPhysicalDeviceFormatProperties`, with the ability to return
extended information in a `pNext` chain of output structures.

### Valid Usage
  * 
    If
Vulkan 1.3 is not supported,
    the [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5) feature is not
    supported,
and
    the [`ycbcr2plane444Formats`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcr2plane444Formats)
    feature is not supported, `format` must not be
    `VK_FORMAT_G8_B8R8_2PLANE_444_UNORM`,
    `VK_FORMAT_G10X6_B10X6R10X6_2PLANE_444_UNORM_3PACK16`,
    `VK_FORMAT_G12X4_B12X4R12X4_2PLANE_444_UNORM_3PACK16`, or
    `VK_FORMAT_G16_B16R16_2PLANE_444_UNORM`

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `pFormatProperties` must be a valid pointer to a `VkFormatProperties2` structure

## See Also

reflink:VK_KHR_get_physical_device_properties2, reflink:VK_VERSION_1_1, [VkFormat](VkFormat.md), `VkFormatProperties2`, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceFormatProperties2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkPhysicalDevice](VkPhysicalDevice.md).
