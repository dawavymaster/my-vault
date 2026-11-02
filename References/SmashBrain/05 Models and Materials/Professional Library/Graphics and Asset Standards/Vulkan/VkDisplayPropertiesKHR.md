---
title: "VkDisplayPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkDisplayPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDisplayPropertiesKHR - Structure describing an available display device

## C Specification

The `VkDisplayPropertiesKHR` structure is defined as:

```c
typedef struct VkDisplayPropertiesKHR {
    VkDisplayKHR                  display;
    const char*                   displayName;
    VkExtent2D                    physicalDimensions;
    VkExtent2D                    physicalResolution;
    VkSurfaceTransformFlagsKHR    supportedTransforms;
    VkBool32                      planeReorderPossible;
    VkBool32                      persistentContent;
} VkDisplayPropertiesKHR;
```

## Members

  * `display` is a handle that is used to refer to the display described
    here.
    This handle will be valid for the lifetime of the Vulkan instance.
  * `displayName` is `NULL` or a pointer to a null-terminated UTF-8
    string containing the name of the display.
    Generally, this will be the name provided by the display's EDID.
    If `NULL`, no suitable name is available.
    If not `NULL`, the string pointed to must remain accessible and
    unmodified as long as `display` is valid.
  * `physicalDimensions` describes the physical width and height of the
    visible portion of the display, in millimeters.
  * `physicalResolution` describes the physical, native, or preferred
    resolution of the display.

## Description

**NOTE**
For devices which have no natural value to return here, implementations
should return the maximum resolution supported.

  * `supportedTransforms` is a bitmask of
    [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) describing which transforms are
    supported by this display.
  * `planeReorderPossible` tells whether the planes on this display can
    have their z order changed.
    If this is `VK_TRUE`, the application can re-arrange the planes on
    this display in any order relative to each other.
  * `persistentContent` tells whether the display supports
    self-refresh/internal buffering.
    If this is true, the application can submit persistent present
    operations on swapchains created against this display.

**NOTE**
Persistent presents may have higher latency, and may use less power when
the screen content is updated infrequently, or when only a portion of the
screen needs to be updated in most frames.

## See Also

reflink:VK_KHR_display, `VkBool32`, `VkDisplayKHR`, `VkDisplayProperties2KHR`, `VkExtent2D`, tlink:VkSurfaceTransformFlagsKHR, [vkGetPhysicalDeviceDisplayPropertiesKHR](vkGetPhysicalDeviceDisplayPropertiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDisplayPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), [vkGetPhysicalDeviceDisplayPropertiesKHR](vkGetPhysicalDeviceDisplayPropertiesKHR.md).
