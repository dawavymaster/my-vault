---
title: "VkImageDrmFormatModifierExplicitCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageDrmFormatModifierExplicitCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageDrmFormatModifierExplicitCreateInfoEXT - Specify that an image be created with the provided DRM format modifier and explicit memory layout

## C Specification

If the `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageDrmFormatModifierExplicitCreateInfoEXT` structure, then the
image will be created with the [Linux DRM
format modifier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier) and memory layout defined by the structure.

The `VkImageDrmFormatModifierExplicitCreateInfoEXT` structure is defined
as:

```c
typedef struct VkImageDrmFormatModifierExplicitCreateInfoEXT {
    VkStructureType               sType;
    const void*                   pNext;
    uint64_t                      drmFormatModifier;
    uint32_t                      drmFormatModifierPlaneCount;
    const VkSubresourceLayout*    pPlaneLayouts;
} VkImageDrmFormatModifierExplicitCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `drmFormatModifier` is the _Linux DRM format modifier_ with which
    the image will be created.
  * `drmFormatModifierPlaneCount` is the number of _memory planes_ in
    the image (as reported by [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md)) as
    well as the length of the `pPlaneLayouts` array.
  * `pPlaneLayouts` is a pointer to an array of
    [VkSubresourceLayout](VkSubresourceLayout.md) structures describing the image's _memory
    planes_.

## Description

The etext:i^th^ member of `pPlaneLayouts` describes the layout of the
image's etext:i^th^ _memory plane_ (that is,
`VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT`).
In each element of `pPlaneLayouts`, the implementation must ignore
`size`.
The implementation calculates the size of each plane, which the application
can query with [vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md).

When creating an image with
`VkImageDrmFormatModifierExplicitCreateInfoEXT`, it is the application's
responsibility to satisfy all valid usage requirements.
However, the implementation must validate that the provided
`pPlaneLayouts`, when combined with the provided `drmFormatModifier`
and other creation parameters in [VkImageCreateInfo](VkImageCreateInfo.md) and its `pNext`
chain, produce a valid image.
(This validation is necessarily implementation-dependent and outside the
scope of Vulkan, and therefore not described by valid usage requirements).
If this validation fails, then `vkCreateImage` returns
`VK_ERROR_INVALID_DRM_FORMAT_MODIFIER_PLANE_LAYOUT_EXT`.

### Valid Usage
  * 
    `drmFormatModifier` must be compatible with the parameters in
    [VkImageCreateInfo](VkImageCreateInfo.md) and its `pNext` chain, as determined by
    querying [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) extended with
    [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md)
  * 
    `drmFormatModifierPlaneCount` must be equal to the
    [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md)::`drmFormatModifierPlaneCount`
    associated with [VkImageCreateInfo](VkImageCreateInfo.md)::`format` and
    `drmFormatModifier`, as found by querying
    [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md)
  * 
    For each element of `pPlaneLayouts`, `size` must be 0
  * 
    For each element of `pPlaneLayouts`, `arrayPitch` must be 0 if
    [VkImageCreateInfo](VkImageCreateInfo.md)::`arrayLayers` is 1
  * 
    For each element of `pPlaneLayouts`, `depthPitch` must be 0 if
    [VkImageCreateInfo](VkImageCreateInfo.md)::`extent`.depth is 1

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_DRM_FORMAT_MODIFIER_EXPLICIT_CREATE_INFO_EXT`
*  `pPlaneLayouts` must be a valid pointer to an array of `drmFormatModifierPlaneCount` [VkSubresourceLayout](VkSubresourceLayout.md) structures
*  `drmFormatModifierPlaneCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkImageCreateInfo](VkImageCreateInfo.md)

## See Also

reflink:VK_EXT_image_drm_format_modifier, [VkStructureType](VkStructureType.md), [VkSubresourceLayout](VkSubresourceLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageDrmFormatModifierExplicitCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [VkSubresourceLayout](VkSubresourceLayout.md), [vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md).
