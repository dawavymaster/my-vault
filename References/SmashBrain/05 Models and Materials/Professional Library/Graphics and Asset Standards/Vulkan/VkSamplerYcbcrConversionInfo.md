---
title: "VkSamplerYcbcrConversionInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerYcbcrConversionInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSamplerYcbcrConversionInfo - Structure specifying {YCbCr} conversion to a sampler or image view

## C Specification

To create a sampler with {YCbCr} conversion enabled, add a
`VkSamplerYcbcrConversionInfo` structure to the `pNext` chain of the
[VkSamplerCreateInfo](VkSamplerCreateInfo.md) structure.
To create a sampler {YCbCr} conversion, the
[`samplerYcbcrConversion`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-samplerYcbcrConversion) feature
must be enabled.
Conversion must be fixed at pipeline creation time, through use of
a combined link:VkDescriptorSetAndBindingMappingEXT.html[embedded sampler and image
mapping^] if using descriptor heaps, or
a combined image sampler with an immutable sampler in
[VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md).

A `VkSamplerYcbcrConversionInfo` must be provided for samplers to be
used with image views that access `VK_IMAGE_ASPECT_COLOR_BIT` if the
format is one of the [formats
that require a sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion)
, or if the image view has an
[external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats)
.

The `VkSamplerYcbcrConversionInfo` structure is defined as:

```c
typedef struct VkSamplerYcbcrConversionInfo {
    VkStructureType             sType;
    const void*                 pNext;
    VkSamplerYcbcrConversion    conversion;
} VkSamplerYcbcrConversionInfo;
```

```c
typedef VkSamplerYcbcrConversionInfo VkSamplerYcbcrConversionInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `conversion` is a `VkSamplerYcbcrConversion` handle created with
    [vkCreateSamplerYcbcrConversion](vkCreateSamplerYcbcrConversion.md).

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLER_YCBCR_CONVERSION_INFO`
*  `conversion` must be a valid `VkSamplerYcbcrConversion` handle

### Structure Chaining
Extends the structures::
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)
  * [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## See Also

reflink:VK_KHR_sampler_ycbcr_conversion, reflink:VK_VERSION_1_1, `VkSamplerYcbcrConversion`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerYcbcrConversionInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateSamplerYcbcrConversion](vkCreateSamplerYcbcrConversion.md).
