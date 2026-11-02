---
title: "VkSurfaceCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSurfaceCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSurfaceCapabilitiesKHR - Structure describing capabilities of a surface

## C Specification

The `VkSurfaceCapabilitiesKHR` structure is defined as:

WARNING: This functionality is superseded by `VK_KHR_get_surface_capabilities2`. See Legacy Functionality for more information.

```c
typedef struct VkSurfaceCapabilitiesKHR {
    uint32_t                         minImageCount;
    uint32_t                         maxImageCount;
    VkExtent2D                       currentExtent;
    VkExtent2D                       minImageExtent;
    VkExtent2D                       maxImageExtent;
    uint32_t                         maxImageArrayLayers;
    VkSurfaceTransformFlagsKHR       supportedTransforms;
    VkSurfaceTransformFlagBitsKHR    currentTransform;
    VkCompositeAlphaFlagsKHR         supportedCompositeAlpha;
    VkImageUsageFlags                supportedUsageFlags;
} VkSurfaceCapabilitiesKHR;
```

## Members

## Description

  * `minImageCount` is the minimum number of images the specified device
    supports for a swapchain created for the surface, and will be at least
    one.
  * `maxImageCount` is the maximum number of images the specified device
    supports for a swapchain created for the surface, and will be either 0,
    or greater than or equal to `minImageCount`.
    A value of 0 means that there is no limit on the number of images,
    though there may be limits related to the total amount of memory used
    by presentable images.
  * `currentExtent` is the current width and height of the surface, or
    the special value $(0xFFFFFFFF, 0xFFFFFFFF)$ indicating that the
    surface size will be determined by the extent of a swapchain targeting
    the surface.
  * `minImageExtent` contains the smallest valid swapchain extent for
    the surface on the specified device.
    The `width` and `height` of the extent will each be less than or
    equal to the corresponding `width` and `height` of
    `currentExtent`, unless `currentExtent` has the special value
    described above.
  * `maxImageExtent` contains the largest valid swapchain extent for the
    surface on the specified device.
    The `width` and `height` of the extent will each be greater than
    or equal to the corresponding `width` and `height` of
    `minImageExtent`.
    The `width` and `height` of the extent will each be greater than
    or equal to the corresponding `width` and `height` of
    `currentExtent`, unless `currentExtent` has the special value
    described above.
  * `maxImageArrayLayers` is the maximum number of layers presentable
    images can have for a swapchain created for this device and surface,
    and will be at least one.
  * `supportedTransforms` is a bitmask of
    [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) indicating the presentation
    transforms supported for the surface on the specified device.
    At least one bit will be set.
  * `currentTransform` is a [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
    indicating the surface's current transform relative to the presentation
    engine's natural orientation.
  * `supportedCompositeAlpha` is a bitmask of
    [VkCompositeAlphaFlagBitsKHR](VkCompositeAlphaFlagBitsKHR.md), representing the alpha compositing
    modes supported by the presentation engine for the surface on the
    specified device, and at least one bit will be set.
    Opaque composition can be achieved in any alpha compositing mode by
    either using an image format that has no alpha component, or by ensuring
    that all pixels in the presentable images have an alpha value of 1.0.
  * `supportedUsageFlags` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md)
    representing the ways the application can use the presentable images of
    a swapchain created
    with [VkPresentModeKHR](VkPresentModeKHR.md) set to
    `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`,
    `VK_PRESENT_MODE_IMMEDIATE_KHR`, `VK_PRESENT_MODE_MAILBOX_KHR`,
    `VK_PRESENT_MODE_FIFO_KHR` or `VK_PRESENT_MODE_FIFO_RELAXED_KHR`
    for the surface on the specified device.
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` must be included in the set.
    Implementations may support additional usages.

**NOTE**
Supported usage flags of a presentable image when using
`VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR` or
`VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR` presentation mode are
provided by
[VkSharedPresentSurfaceCapabilities2KHR](VkSharedPresentSurfaceCapabilities2KHR.md) or
[VkSharedPresentSurfaceCapabilitiesKHR](VkSharedPresentSurfaceCapabilitiesKHR.md).

**NOTE**
Formulas such as $min(N, `maxImageCount`)$ are not correct, since
`maxImageCount` may be zero.

## See Also

reflink:VK_KHR_surface, tlink:VkCompositeAlphaFlagsKHR, `VkExtent2D`, tlink:VkImageUsageFlags, [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), tlink:VkSurfaceTransformFlagsKHR, [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSurfaceCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCompositeAlphaFlagBitsKHR](VkCompositeAlphaFlagBitsKHR.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkSharedPresentSurfaceCapabilities2KHR](VkSharedPresentSurfaceCapabilities2KHR.md), [VkSharedPresentSurfaceCapabilitiesKHR](VkSharedPresentSurfaceCapabilitiesKHR.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md).
