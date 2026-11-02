---
title: "VkDescriptorBufferBindingInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorBufferBindingInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorBufferBindingInfoEXT - Structure specifying descriptor buffer binding information

## C Specification

Data describing a descriptor buffer binding is passed in a
`VkDescriptorBufferBindingInfoEXT` structure:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
typedef struct VkDescriptorBufferBindingInfoEXT {
    VkStructureType       sType;
    const void*           pNext;
    VkDeviceAddress       address;
    VkBufferUsageFlags    usage;
} VkDescriptorBufferBindingInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `address` is a `VkDeviceAddress` specifying the device
    address defining the descriptor buffer to be bound.
  * `usage` is a bitmask of [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md) specifying the
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`usage` for the buffer from which
    `address` was queried.
    Usage flags other than
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT`,
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT`, and
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT` are
    ignored.

## Description

If the `pNext` chain includes a [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)
structure, [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)::`usage` from that
structure is used instead of `usage` from this structure.

### Valid Usage

  * 
    {empty}
    If the `pNext` chain does not include a
    [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) structure,
    `usage` must be a valid combination of [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md)
    values
  * 
    {empty}
    If the `pNext` chain does not include a
    [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) structure,
    `usage` must not be 0
  * 
    The `usage` must include at least one of
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT`,
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT`, or
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If [[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`bufferlessPushDescriptors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-bufferlessPushDescriptors)
    is `VK_FALSE`, and `usage` contains
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`, then
    the `pNext` chain must include a
    `VkDescriptorBufferBindingPushDescriptorBufferHandleEXT` structure
  * 
    `address` must be aligned to
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`descriptorBufferOffsetAlignment`
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT`, `address`
    must be a device address allocated to the application from a buffer
    created with the `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT`
    usage flag set
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT`, `address`
    must be a device address allocated to the application from a buffer
    created with the
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT` usage flag set
  * 
    If `usage` includes
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`,
    `address` must be a device address allocated to the application
    from a buffer created with the
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT` usage
    flag set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_BUFFER_BINDING_INFO_EXT`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) or `VkDescriptorBufferBindingPushDescriptorBufferHandleEXT`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `address` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_EXT_descriptor_buffer, tlink:VkBufferUsageFlags, `VkDeviceAddress`, [VkStructureType](VkStructureType.md), [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorBufferBindingInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md), [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [VkStructureType](VkStructureType.md), [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md).
