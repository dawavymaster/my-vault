---
title: "vkGetDescriptorSetLayoutSizeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# vkGetDescriptorSetLayoutSizeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDescriptorSetLayoutSizeEXT - Get the size of a descriptor set layout in memory

## C Specification

To determine the amount of memory needed to store all descriptors with a
given layout, call:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
void vkGetDescriptorSetLayoutSizeEXT(
    VkDevice                                    device,
    VkDescriptorSetLayout                       layout,
    VkDeviceSize*                               pLayoutSizeInBytes);
```

## Parameters

  * `device` is the logical device that gets the size.
  * `layout` is the descriptor set layout being queried.
  * `pLayoutSizeInBytes` is a pointer to `VkDeviceSize` where the
    size in bytes will be written.

## Description

The size of a descriptor set layout will be at least as large as the sum
total of the size of all descriptors in the layout, and may be larger.
This size represents the amount of memory that will be required to store all
of the descriptors for this layout in memory, when placed according to the
layout's offsets as obtained by
[vkGetDescriptorSetLayoutBindingOffsetEXT](vkGetDescriptorSetLayoutBindingOffsetEXT.md).

If any `binding` in `layout` is
`VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`, the returned size
includes space for the maximum `descriptorCount` descriptors as declared
for that `binding`.
To compute the required size of a descriptor set with a
`VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`:

  {empty}:: $size = offset + descriptorSize {times}
            variableDescriptorCount$

where $offset$ is obtained by
[vkGetDescriptorSetLayoutBindingOffsetEXT](vkGetDescriptorSetLayoutBindingOffsetEXT.md) and $descriptorSize$ is
the size of the relevant descriptor as obtained from
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), and
$variableDescriptorCount$ is the equivalent of
[VkDescriptorSetVariableDescriptorCountAllocateInfo](VkDescriptorSetVariableDescriptorCountAllocateInfo.md)::`pDescriptorCounts`.
For `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`,
$variableDescriptorCount$ is the size in bytes for the inline uniform
block, and $descriptorSize$ is 1.

If
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`combinedImageSamplerDescriptorSingleArray`
is `VK_FALSE` and the variable descriptor type is
`VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
$variableDescriptorCount$ is always considered to be the upper bound.

### Valid Usage
  * 
    The [`descriptorBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBuffer) feature must
    be enabled
  * 
    `layout` must have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT` flag set
  * 
    `layout` must have not been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT` flag set
  * 
    `layout` must have not been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`
    flag set

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `layout` must be a valid `VkDescriptorSetLayout` handle
*  `pLayoutSizeInBytes` must be a valid pointer to a `VkDeviceSize` value
*  `layout` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_EXT_descriptor_buffer, `VkDescriptorSetLayout`, `VkDevice`, `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDescriptorSetLayoutSizeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetVariableDescriptorCountAllocateInfo](VkDescriptorSetVariableDescriptorCountAllocateInfo.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [vkGetDescriptorSetLayoutBindingOffsetEXT](vkGetDescriptorSetLayoutBindingOffsetEXT.md).
