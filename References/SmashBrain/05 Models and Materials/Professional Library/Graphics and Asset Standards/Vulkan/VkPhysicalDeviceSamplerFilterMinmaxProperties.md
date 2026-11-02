---
title: "VkPhysicalDeviceSamplerFilterMinmaxProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceSamplerFilterMinmaxProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceSamplerFilterMinmaxProperties - Structure describing sampler filter minmax limits that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceSamplerFilterMinmaxProperties` structure is defined
as:

```c
typedef struct VkPhysicalDeviceSamplerFilterMinmaxProperties {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           filterMinmaxSingleComponentFormats;
    VkBool32           filterMinmaxImageComponentMapping;
} VkPhysicalDeviceSamplerFilterMinmaxProperties;
```

```c
typedef VkPhysicalDeviceSamplerFilterMinmaxProperties VkPhysicalDeviceSamplerFilterMinmaxPropertiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}limits-filterMinmaxSingleComponentFormats]]
    `filterMinmaxSingleComponentFormats` is a boolean value indicating
    whether a minimum set of required formats support min/max filtering.
  * [[{anchor-prefix}limits-filterMinmaxImageComponentMapping]]
    `filterMinmaxImageComponentMapping` is a boolean value indicating
    whether the implementation supports non-identity component mapping of
    the image when doing min/max filtering.

If the `VkPhysicalDeviceSamplerFilterMinmaxProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

If `filterMinmaxSingleComponentFormats` is `VK_TRUE`, the following
formats must support the
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT` feature with
`VK_IMAGE_TILING_OPTIMAL`, if they support
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT`:

  * `VK_FORMAT_R8_UNORM`
  * `VK_FORMAT_R8_SNORM`
  * `VK_FORMAT_R16_UNORM`
  * `VK_FORMAT_R16_SNORM`
  * `VK_FORMAT_R16_SFLOAT`
  * `VK_FORMAT_R32_SFLOAT`
  * `VK_FORMAT_D16_UNORM`
  * `VK_FORMAT_X8_D24_UNORM_PACK32`
  * `VK_FORMAT_D32_SFLOAT`
  * `VK_FORMAT_D16_UNORM_S8_UINT`
  * `VK_FORMAT_D24_UNORM_S8_UINT`
  * `VK_FORMAT_D32_SFLOAT_S8_UINT`

If the format is a depth/stencil format, this bit only specifies that the
depth aspect (not the stencil aspect) of an image of this format supports
min/max filtering, and that min/max filtering of the depth aspect is
supported when depth compare is disabled in the sampler.

If `filterMinmaxImageComponentMapping` is `VK_FALSE` the component
mapping of the image view used with min/max filtering must have been
created with the `r` component set to the
[identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings).
Only the `r` component of the sampled image value is defined; reading
other component values results in poison.
If `filterMinmaxImageComponentMapping` is `VK_TRUE` this restriction
does not apply and image component mapping works as normal.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SAMPLER_FILTER_MINMAX_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_sampler_filter_minmax, reflink:VK_VERSION_1_2, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceSamplerFilterMinmaxProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
