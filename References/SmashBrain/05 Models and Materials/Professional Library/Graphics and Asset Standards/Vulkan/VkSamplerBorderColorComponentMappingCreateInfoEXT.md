---
title: "VkSamplerBorderColorComponentMappingCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerBorderColorComponentMappingCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSamplerBorderColorComponentMappingCreateInfoEXT - Structure specifying the component mapping of the border color

## C Specification

If the sampler is created with `VK_BORDER_COLOR_FLOAT_OPAQUE_BLACK`,
`VK_BORDER_COLOR_INT_OPAQUE_BLACK`,
`VK_BORDER_COLOR_FLOAT_CUSTOM_EXT`, or
`VK_BORDER_COLOR_INT_CUSTOM_EXT` `borderColor`, and that sampler
will be combined with an image view that does not have an
[identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings), and
[VkPhysicalDeviceBorderColorSwizzleFeaturesEXT](VkPhysicalDeviceBorderColorSwizzleFeaturesEXT.md)::`borderColorSwizzleFromImage`
is not enabled, then it is necessary to specify the component mapping of the
border color, by including the
`VkSamplerBorderColorComponentMappingCreateInfoEXT` structure in the
[VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`pNext` chain, to get defined results.

The `VkSamplerBorderColorComponentMappingCreateInfoEXT` structure is
defined as:

```c
typedef struct VkSamplerBorderColorComponentMappingCreateInfoEXT {
    VkStructureType       sType;
    const void*           pNext;
    VkComponentMapping    components;
    VkBool32              srgb;
} VkSamplerBorderColorComponentMappingCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `components` is a [VkComponentMapping](VkComponentMapping.md) structure specifying a
    remapping of the border color components.
  * `srgb` indicates that the sampler will be combined with an image
    view that has an image format which is sRGB encoded.

## Description

The [VkComponentMapping](VkComponentMapping.md) `components` member describes a remapping
from components of the border color to components of the vector returned by
shader image instructions when the border color is used.

### Valid Usage
  * 
    The [`borderColorSwizzle`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-borderColorSwizzle) feature
    must be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLER_BORDER_COLOR_COMPONENT_MAPPING_CREATE_INFO_EXT`
*  `components` must be a valid [VkComponentMapping](VkComponentMapping.md) structure

### Structure Chaining
Extends the structure::
  * [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## See Also

reflink:VK_EXT_border_color_swizzle, `VkBool32`, [VkComponentMapping](VkComponentMapping.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerBorderColorComponentMappingCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkPhysicalDeviceBorderColorSwizzleFeaturesEXT](VkPhysicalDeviceBorderColorSwizzleFeaturesEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStructureType](VkStructureType.md).
