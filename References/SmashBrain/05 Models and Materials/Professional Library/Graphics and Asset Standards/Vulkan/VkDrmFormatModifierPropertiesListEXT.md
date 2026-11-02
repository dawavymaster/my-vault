---
title: "VkDrmFormatModifierPropertiesListEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkDrmFormatModifierPropertiesListEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDrmFormatModifierPropertiesListEXT - Structure specifying the list of DRM format modifiers supported for a format

## C Specification

To obtain the list of [Linux DRM format
modifiers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier) compatible with a [VkFormat](VkFormat.md), add a
`VkDrmFormatModifierPropertiesListEXT` structure to the `pNext`
chain of `VkFormatProperties2`.

The `VkDrmFormatModifierPropertiesListEXT` structure is defined as:

```c
typedef struct VkDrmFormatModifierPropertiesListEXT {
    VkStructureType                      sType;
    void*                                pNext;
    uint32_t                             drmFormatModifierCount;
    VkDrmFormatModifierPropertiesEXT*    pDrmFormatModifierProperties;
} VkDrmFormatModifierPropertiesListEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `drmFormatModifierCount` is an inout parameter related to the number
    of modifiers compatible with the `format`, as described below.
  * `pDrmFormatModifierProperties` is either `NULL` or a pointer to an
    array of [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md) structures.

## Description

If `pDrmFormatModifierProperties` is `NULL`, then the function returns
in `drmFormatModifierCount` the number of modifiers compatible with the
queried `format`.
Otherwise, the application must set `drmFormatModifierCount` to the
length of the array `pDrmFormatModifierProperties`; the function will
write at most `drmFormatModifierCount` elements to the array, and will
return in `drmFormatModifierCount` the number of elements written.

Among the elements in array `pDrmFormatModifierProperties`, each
returned `drmFormatModifier` must be unique.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DRM_FORMAT_MODIFIER_PROPERTIES_LIST_EXT`

### Structure Chaining
Extends the structure::
  * `VkFormatProperties2`

## See Also

reflink:VK_EXT_image_drm_format_modifier, [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDrmFormatModifierPropertiesListEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).
