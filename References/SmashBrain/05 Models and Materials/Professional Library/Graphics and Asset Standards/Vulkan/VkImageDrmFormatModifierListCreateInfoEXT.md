---
title: "VkImageDrmFormatModifierListCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageDrmFormatModifierListCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageDrmFormatModifierListCreateInfoEXT - Specify that an image must be created with a DRM format modifier from the provided list

## C Specification

If the `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageDrmFormatModifierListCreateInfoEXT` structure, then the image
will be created with one of the [Linux DRM
format modifiers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier) listed in the structure.
The choice of modifier
can be influenced by also including a
[VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md) structure in the `pNext` chain,
but otherwise, it
is implementation-dependent.

The `VkImageDrmFormatModifierListCreateInfoEXT` structure is defined as:

```c
typedef struct VkImageDrmFormatModifierListCreateInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           drmFormatModifierCount;
    const uint64_t*    pDrmFormatModifiers;
} VkImageDrmFormatModifierListCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `drmFormatModifierCount` is the length of the
    `pDrmFormatModifiers` array.
  * `pDrmFormatModifiers` is a pointer to an array of _Linux DRM format
    modifiers_.

## Description

### Valid Usage
  * 
    Each _modifier_ in `pDrmFormatModifiers` must be compatible with
    the parameters in [VkImageCreateInfo](VkImageCreateInfo.md) and its `pNext` chain, as
    determined by querying [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) extended
    with [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_DRM_FORMAT_MODIFIER_LIST_CREATE_INFO_EXT`
*  `pDrmFormatModifiers` must be a valid pointer to an array of `drmFormatModifierCount` `uint64_t` values
*  `drmFormatModifierCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkImageCreateInfo](VkImageCreateInfo.md)

## See Also

reflink:VK_EXT_image_drm_format_modifier, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageDrmFormatModifierListCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md), [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md).
