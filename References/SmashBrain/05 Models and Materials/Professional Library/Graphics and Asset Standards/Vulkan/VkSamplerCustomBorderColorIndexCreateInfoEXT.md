---
title: "VkSamplerCustomBorderColorIndexCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerCustomBorderColorIndexCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSamplerCustomBorderColorIndexCreateInfoEXT - Structure specifying the custom border color index for a sampler

## C Specification

The `VkSamplerCustomBorderColorIndexCreateInfoEXT` structure is defined
as:

```c
typedef struct VkSamplerCustomBorderColorIndexCreateInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           index;
} VkSamplerCustomBorderColorIndexCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `index` is the `uint32_t` index value to use with the sampler.

## Description

If this structure is included in the `pNext` chain of
[VkSamplerCreateInfo](VkSamplerCreateInfo.md), the value of `index` will be used for the
custom border color registration.
`index` does not need to be registered at the point that a sampler
object is created or a sampler descriptor is written; as long as it is
registered when any use of the sampler is recorded to a command, and remains
registered while the sampler is in use.
The color registered with the index and the color specified in the sampler
must be identically defined.

If this structure is not provided when creating a sampler object with a
custom border color, it is equivalent to registering a new custom border
color by calling [vkRegisterCustomBorderColorEXT](vkRegisterCustomBorderColorEXT.md) with that custom
border color value, and using that value as `index` in this structure.
This implicit registration will be implicitly unregistered when the sampler
is destroyed.

If this structure is not provided when creating a sampler object without a
custom border color, it is equivalent to setting `index` to 0.

### Valid Usage
  * 
    `index` must be less than [`maxCustomBorderColorSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxCustomBorderColorSamplers)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLER_CUSTOM_BORDER_COLOR_INDEX_CREATE_INFO_EXT`

### Structure Chaining
Extends the structure::
  * [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## See Also

reflink:VK_EXT_custom_border_color, reflink:VK_EXT_descriptor_heap, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerCustomBorderColorIndexCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStructureType](VkStructureType.md), [vkRegisterCustomBorderColorEXT](vkRegisterCustomBorderColorEXT.md).
