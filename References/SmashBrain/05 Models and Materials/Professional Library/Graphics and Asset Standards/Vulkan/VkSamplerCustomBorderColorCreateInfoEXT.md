---
title: "VkSamplerCustomBorderColorCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerCustomBorderColorCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSamplerCustomBorderColorCreateInfoEXT - Structure specifying custom border color

## C Specification

In addition to the predefined border color values, applications can provide
a custom border color value by including the
`VkSamplerCustomBorderColorCreateInfoEXT` structure in the
[VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`pNext` chain.

The `VkSamplerCustomBorderColorCreateInfoEXT` structure is defined as:

```c
typedef struct VkSamplerCustomBorderColorCreateInfoEXT {
    VkStructureType      sType;
    const void*          pNext;
    VkClearColorValue    customBorderColor;
    VkFormat             format;
} VkSamplerCustomBorderColorCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `customBorderColor` is a [VkClearColorValue](VkClearColorValue.md) representing the
    desired custom sampler border color.
  * `format` is a [VkFormat](VkFormat.md) representing the format of the sampled
    image view(s).
    This field may be `VK_FORMAT_UNDEFINED` if the
    [`customBorderColorWithoutFormat`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customBorderColorWithoutFormat) feature is enabled.

## Description

**NOTE**
If `format` is a depth/stencil format, the aspect is determined by the
value of [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`borderColor`.
If [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`borderColor` is
`VK_BORDER_COLOR_FLOAT_CUSTOM_EXT`, the depth aspect is considered.
If [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`borderColor` is
`VK_BORDER_COLOR_INT_CUSTOM_EXT`, the stencil aspect is considered.

If `format` is `VK_FORMAT_UNDEFINED`, the
[VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`borderColor` is
`VK_BORDER_COLOR_INT_CUSTOM_EXT`, and the sampler is used with an image
with a stencil format, then the implementation must source the custom
border color from either the first or second components of
[VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`borderColor` and should source it from the
first component.

In some cases, implementations may return undefined: values instead of the
specified custom border color when used on `VK_QUEUE_COMPUTE_BIT` queues
that do not also support `VK_QUEUE_GRAPHICS_BIT`.
Undefined: values may also be returned in task shaders.

**NOTE**
Tests added in 2026 revealed issues around custom border colors on AMD in
compute-only queues and with task shaders, that were not fixable in
software.
While this will be fixed in future hardware, there is no reasonable
workaround for existing hardware.
Use of standard border colors is unaffected.

### Valid Usage
  * 
    If `format` is not `VK_FORMAT_UNDEFINED` and `format` is not
    a depth/stencil format then the
    [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`borderColor` type must match the
    sampled type of the provided `format`, as shown in the _SPIR-V Type_
    column of the [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat) table
  * 
    If the [`customBorderColorWithoutFormat`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customBorderColorWithoutFormat) feature is not enabled then
    `format` must not be `VK_FORMAT_UNDEFINED`
  * 
    If the sampler is used to sample an image view of
    `VK_FORMAT_B4G4R4A4_UNORM_PACK16`,
    `VK_FORMAT_B5G6R5_UNORM_PACK16`,
    `VK_FORMAT_A1B5G5R5_UNORM_PACK16`,
    or `VK_FORMAT_B5G5R5A1_UNORM_PACK16` format then `format` must
    not be `VK_FORMAT_UNDEFINED`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLER_CUSTOM_BORDER_COLOR_CREATE_INFO_EXT`
*  `format` must be a valid [VkFormat](VkFormat.md) value

### Structure Chaining
Extends the structure::
  * [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## See Also

reflink:VK_EXT_custom_border_color, [VkClearColorValue](VkClearColorValue.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md), [vkRegisterCustomBorderColorEXT](vkRegisterCustomBorderColorEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerCustomBorderColorCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkClearColorValue](VkClearColorValue.md), [VkFormat](VkFormat.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStructureType](VkStructureType.md), [vkRegisterCustomBorderColorEXT](vkRegisterCustomBorderColorEXT.md).
