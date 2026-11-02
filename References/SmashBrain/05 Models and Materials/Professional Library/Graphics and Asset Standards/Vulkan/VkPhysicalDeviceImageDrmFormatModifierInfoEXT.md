---
title: "VkPhysicalDeviceImageDrmFormatModifierInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceImageDrmFormatModifierInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceImageDrmFormatModifierInfoEXT - Structure specifying a DRM format modifier as image creation parameter

## C Specification

To query the image capabilities that are compatible with a
[Linux DRM format modifier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier), set
[VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`tiling` to
`VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT` and add a
`VkPhysicalDeviceImageDrmFormatModifierInfoEXT` structure to the
`pNext` chain of [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md).

The `VkPhysicalDeviceImageDrmFormatModifierInfoEXT` structure is defined
as:

```c
typedef struct VkPhysicalDeviceImageDrmFormatModifierInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    uint64_t           drmFormatModifier;
    VkSharingMode      sharingMode;
    uint32_t           queueFamilyIndexCount;
    const uint32_t*    pQueueFamilyIndices;
} VkPhysicalDeviceImageDrmFormatModifierInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `drmFormatModifier` is the image's _Linux DRM format modifier_,
    corresponding to
    [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md)::`drmFormatModifier`
    or to
    [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md)::`pDrmFormatModifiers`.
  * `sharingMode` specifies how the image will be accessed by multiple
    queue families.
  * `queueFamilyIndexCount` is the number of entries in the
    `pQueueFamilyIndices` array.
  * `pQueueFamilyIndices` is a pointer to an array of queue families
    that will access the image.
    It is ignored if `sharingMode` is not
    `VK_SHARING_MODE_CONCURRENT`.

## Description

If the `drmFormatModifier` is incompatible with the parameters specified
in [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) and its `pNext` chain, then
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) returns
`VK_ERROR_FORMAT_NOT_SUPPORTED`.
The implementation must support the query of any `drmFormatModifier`,
including unknown and invalid modifier values.

### Valid Usage
  * 
    If `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, then
    `pQueueFamilyIndices` must be a valid pointer to an array of
    `queueFamilyIndexCount` `uint32_t` values
  * 
    If the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is
    supported and `sharingMode` is `VK_SHARING_MODE_CONCURRENT`,
    then `queueFamilyIndexCount` must be greater than `0`
  * 
    If
    the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is not
    supported and
    `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, then
    `queueFamilyIndexCount` must be greater than `1`
  * 
    If `sharingMode` is `VK_SHARING_MODE_CONCURRENT`, each element
    of `pQueueFamilyIndices` must be unique and must be less than the
    `pQueueFamilyPropertyCount` returned by
    [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md) for the
    `physicalDevice` that was used to create `device`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_DRM_FORMAT_MODIFIER_INFO_EXT`
*  `sharingMode` must be a valid [VkSharingMode](VkSharingMode.md) value

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)

## See Also

reflink:VK_EXT_image_drm_format_modifier, [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceImageDrmFormatModifierInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md), [VkImageDrmFormatModifierListCreateInfoEXT](VkImageDrmFormatModifierListCreateInfoEXT.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md).
