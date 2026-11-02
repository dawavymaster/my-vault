---
title: "VkDrmFormatModifierPropertiesList2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkDrmFormatModifierPropertiesList2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDrmFormatModifierPropertiesList2EXT - Structure specifying the list of DRM format modifiers supported for a format

## C Specification

The list of [Linux DRM format modifiers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier)
compatible with a [VkFormat](VkFormat.md) can be obtained by adding a
`VkDrmFormatModifierPropertiesList2EXT` structure to the `pNext`
chain of `VkFormatProperties2`.

The `VkDrmFormatModifierPropertiesList2EXT` structure is defined as:

```c
typedef struct VkDrmFormatModifierPropertiesList2EXT {
    VkStructureType                       sType;
    void*                                 pNext;
    uint32_t                              drmFormatModifierCount;
    VkDrmFormatModifierProperties2EXT*    pDrmFormatModifierProperties;
} VkDrmFormatModifierPropertiesList2EXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `drmFormatModifierCount` is an inout parameter related to the number
    of modifiers compatible with the `format`, as described below.
  * `pDrmFormatModifierProperties` is either `NULL` or a pointer to an
    array of `VkDrmFormatModifierProperties2EXT` structures.

## Description

If `pDrmFormatModifierProperties` is `NULL`, the number of modifiers
compatible with the queried `format` is returned in
`drmFormatModifierCount`.
Otherwise, the application must set `drmFormatModifierCount` to the
length of the array `pDrmFormatModifierProperties`; the function will
write at most `drmFormatModifierCount` elements to the array, and will
return in `drmFormatModifierCount` the number of elements written.

Among the elements in array `pDrmFormatModifierProperties`, each
returned `drmFormatModifier` must be unique.

Among the elements in array `pDrmFormatModifierProperties`, the bits
reported in `drmFormatModifierTilingFeatures` must include the bits
reported in the corresponding element of
[VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md)::`pDrmFormatModifierProperties`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DRM_FORMAT_MODIFIER_PROPERTIES_LIST_2_EXT`

### Structure Chaining
Extends the structure::
  * `VkFormatProperties2`

## See Also

reflink:VK_EXT_image_drm_format_modifier, reflink:VK_KHR_format_feature_flags2, reflink:VK_VERSION_1_3, `VkDrmFormatModifierProperties2EXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDrmFormatModifierPropertiesList2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDrmFormatModifierPropertiesListEXT](VkDrmFormatModifierPropertiesListEXT.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).
