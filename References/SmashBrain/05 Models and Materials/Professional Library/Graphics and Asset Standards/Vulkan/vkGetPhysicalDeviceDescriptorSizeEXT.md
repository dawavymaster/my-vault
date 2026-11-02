---
title: "vkGetPhysicalDeviceDescriptorSizeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceDescriptorSizeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceDescriptorSizeEXT - Report specific descriptor sizes for each descriptor type

## C Specification

To query the size of a heap descriptor for a specific
[VkDescriptorType](VkDescriptorType.md), call:

```c
VkDeviceSize vkGetPhysicalDeviceDescriptorSizeEXT(
    VkPhysicalDevice                            physicalDevice,
    VkDescriptorType                            descriptorType);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    descriptor sizes.
  * `descriptorType` is a [VkDescriptorType](VkDescriptorType.md) specifying the type of
    heap descriptor to query the size for.

## Description

The return value of this function will be a `VkDeviceSize` indicating
the size in bytes ($N$) of a heap descriptor with a type equal to
`descriptorType`.
When a descriptor of this type is written by
[vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md) or [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md),
only the first $N$ bytes are written; the rest will not be accessed and
can be safely discarded when copying descriptors around.
Additionally, those first $N$ bytes are the only bytes that will be
accessed when the descriptor is accessed in the shader.
$N$ will never be larger than the applicable limits in
[VkPhysicalDeviceDescriptorHeapTensorPropertiesARM](VkPhysicalDeviceDescriptorHeapTensorPropertiesARM.md) or
[VkPhysicalDeviceDescriptorHeapPropertiesEXT](VkPhysicalDeviceDescriptorHeapPropertiesEXT.md).

**NOTE**
Values returned by this function may be non power-of-two.

**NOTE**
This command is not intended for general use, and is for tools that already
take advantage of tighter packing with other similar features
(e.g. ``VK_EXT_descriptor_buffer``)
to optimize accesses in some cases.
Applications can safely ignore this function and are advised to do so, to
avoid depending on non-portable packing.

### Valid Usage
  * 
    `descriptorType` must be one of `VK_DESCRIPTOR_TYPE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`,
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`,
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`,
    `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR`,
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV`,
    `VK_DESCRIPTOR_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_NV`,
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM`,
    or `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `descriptorType` must be a valid [VkDescriptorType](VkDescriptorType.md) value

## See Also

reflink:VK_EXT_descriptor_heap, [VkDescriptorType](VkDescriptorType.md), [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceDescriptorSizeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorType](VkDescriptorType.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceDescriptorHeapPropertiesEXT](VkPhysicalDeviceDescriptorHeapPropertiesEXT.md), [VkPhysicalDeviceDescriptorHeapTensorPropertiesARM](VkPhysicalDeviceDescriptorHeapTensorPropertiesARM.md), [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md), [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md).
