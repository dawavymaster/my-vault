---
title: "VkSurfaceCapabilities2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSurfaceCapabilities2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSurfaceCapabilities2KHR - Structure describing capabilities of a surface

## C Specification

The `VkSurfaceCapabilities2KHR` structure is defined as:

```c
typedef struct VkSurfaceCapabilities2KHR {
    VkStructureType             sType;
    void*                       pNext;
    VkSurfaceCapabilitiesKHR    surfaceCapabilities;
} VkSurfaceCapabilities2KHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `surfaceCapabilities` is a [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md) structure
    describing the capabilities of the specified surface.

## Description

If the ``VK_GOOGLE_surfaceless_query`` extension is enabled and
[VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md)::`surface` in the
[vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md) call is
dlink:VK_NULL_HANDLE, the values returned in `minImageCount`,
`maxImageCount`, `currentExtent`, and `currentTransform` will
not reflect that of any surface and will instead be as such:

  * `minImageCount` and `maxImageCount` will be $0xFFFFFFFF$
  * `currentExtent` will be $(0xFFFFFFFF, 0xFFFFFFFF)$
  * `currentTransform` will be
    `VK_SURFACE_TRANSFORM_INHERIT_BIT_KHR`

Only usage flags representable in [VkImageUsageFlagBits](VkImageUsageFlagBits.md) are returned in
`surfaceCapabilities`.supportedUsageFlags.
If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, all usage flags are returned in
[VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`usage`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SURFACE_CAPABILITIES_2_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkDisplayNativeHdrSurfaceCapabilitiesAMD`, [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkLatencySurfaceCapabilitiesNV](VkLatencySurfaceCapabilitiesNV.md), [VkPresentTimingSurfaceCapabilitiesEXT](VkPresentTimingSurfaceCapabilitiesEXT.md), [VkSharedPresentSurfaceCapabilities2KHR](VkSharedPresentSurfaceCapabilities2KHR.md), [VkSharedPresentSurfaceCapabilitiesKHR](VkSharedPresentSurfaceCapabilitiesKHR.md), [VkSurfaceCapabilitiesFullScreenExclusiveEXT](VkSurfaceCapabilitiesFullScreenExclusiveEXT.md), [VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE](VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE.md), `VkSurfaceCapabilitiesPresentBarrierNV`, [VkSurfaceCapabilitiesPresentId2KHR](VkSurfaceCapabilitiesPresentId2KHR.md), `VkSurfaceCapabilitiesPresentWait2KHR`, [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md), [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md), [VkSurfaceProtectedCapabilitiesKHR](VkSurfaceProtectedCapabilitiesKHR.md), or `VkSwapchainFlagsSurfaceCapabilitiesEXT`
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_get_surface_capabilities2, [VkStructureType](VkStructureType.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSurfaceCapabilities2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkLatencySurfaceCapabilitiesNV](VkLatencySurfaceCapabilitiesNV.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkPresentTimingSurfaceCapabilitiesEXT](VkPresentTimingSurfaceCapabilitiesEXT.md), [VkSharedPresentSurfaceCapabilities2KHR](VkSharedPresentSurfaceCapabilities2KHR.md), [VkSharedPresentSurfaceCapabilitiesKHR](VkSharedPresentSurfaceCapabilitiesKHR.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilitiesFullScreenExclusiveEXT](VkSurfaceCapabilitiesFullScreenExclusiveEXT.md), [VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE](VkSurfaceCapabilitiesHdrSmpteSt209450GOOGLE.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [VkSurfaceCapabilitiesPresentId2KHR](VkSurfaceCapabilitiesPresentId2KHR.md), [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md), [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md), [VkSurfaceProtectedCapabilitiesKHR](VkSurfaceProtectedCapabilitiesKHR.md), [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md).
