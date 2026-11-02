---
title: "VkDescriptorPoolSize"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorPoolSize

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorPoolSize - Structure specifying descriptor pool size

## C Specification

The `VkDescriptorPoolSize` structure is defined as:

```c
typedef struct VkDescriptorPoolSize {
    VkDescriptorType    type;
    uint32_t            descriptorCount;
} VkDescriptorPoolSize;
```

## Members

  * `type` is the type of descriptor.
  * `descriptorCount` is the number of descriptors of that type to
    allocate.
    If `type` is `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then
    `descriptorCount` is the number of bytes to allocate for descriptors
    of this type.

## Description

**NOTE**
When creating a descriptor pool that will contain descriptors for combined
image samplers with [{YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion), an
application needs to account for non-trivial descriptor consumption when
choosing the `descriptorCount` value, as indicated by
[VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md)::`combinedImageSamplerDescriptorCount`.

For simplicity, the application can use the
[VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md)::`maxCombinedImageSamplerDescriptorCount`
property to conservatively size the `descriptorCount` value instead of
querying `combinedImageSamplerDescriptorCount` for each format.

Applications must use `maxCombinedImageSamplerDescriptorCount` to size
the `descriptorCount` value for image samplers with an
[Android external
format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats) as it is not possible to query
`combinedImageSamplerDescriptorCount` for those formats.

### Valid Usage
  * 
    `descriptorCount` must be greater than `0`
  * 
    If `type` is `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then
    `descriptorCount` must be a multiple of `4`

### Valid Usage (Implicit)
*  `type` must be a valid [VkDescriptorType](VkDescriptorType.md) value

## See Also

reflink:VK_VERSION_1_0, [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md), [VkDescriptorType](VkDescriptorType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorPoolSize).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md), [VkDescriptorType](VkDescriptorType.md), [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md), [VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md).
