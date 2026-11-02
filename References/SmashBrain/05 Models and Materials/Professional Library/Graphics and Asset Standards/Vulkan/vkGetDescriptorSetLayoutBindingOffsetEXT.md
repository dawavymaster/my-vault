---
title: "vkGetDescriptorSetLayoutBindingOffsetEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# vkGetDescriptorSetLayoutBindingOffsetEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDescriptorSetLayoutBindingOffsetEXT - Get the offset of a binding within a descriptor set layout

## C Specification

To get the offset of a binding within a descriptor set layout in memory,
call:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
void vkGetDescriptorSetLayoutBindingOffsetEXT(
    VkDevice                                    device,
    VkDescriptorSetLayout                       layout,
    uint32_t                                    binding,
    VkDeviceSize*                               pOffset);
```

## Parameters

  * `device` is the logical device that gets the offset.
  * `layout` is the descriptor set layout being queried.
  * `binding` is the binding number being queried.
  * `pOffset` is a pointer to `VkDeviceSize` where the byte
    offset of the binding will be written.

## Description

Each binding in a descriptor set layout is assigned an offset in memory by
the implementation.
When a shader accesses a resource with that binding, it will access the
bound descriptor buffer from that offset to look for its descriptor.
This command provides an application with that offset, so that descriptors
can be placed in the correct locations.
The precise location accessed by a shader for a given descriptor is as
follows:

  {empty}:: $location = bufferAddress {plus} setOffset {plus}
            descriptorOffset {plus} (arrayElement {times} descriptorSize)$

where $bufferAddress$ and $setOffset$ are the base address and
offset for the identified descriptor set as specified by
[vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md) and
[vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md), $descriptorOffset$ is the
offset for the binding returned by this command, $arrayElement$ is the
index into the array specified in the shader, and $descriptorSize$ is
the size of the relevant descriptor as obtained from
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md).
Applications are responsible for placing valid descriptors at the expected
location in order for a shader to access it.
The overall offset added to $bufferAddress$ to calculate $location$
must be less than
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxSamplerDescriptorBufferRange`
for samplers and
[VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxResourceDescriptorBufferRange`
for resources.

If any `binding` in `layout` is
`VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`, that
`binding` must have the largest offset of any `binding`.

A descriptor `binding` with type `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`
can be used.
Any potential types in
[VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md)::`pDescriptorTypes` for
`binding` share the same offset.
If the size of the [mutable descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-mutable) is larger
than the size of a concrete descriptor type being accessed, the padding area
is ignored by the implementation.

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
*  `pOffset` must be a valid pointer to a `VkDeviceSize` value
*  `layout` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_EXT_descriptor_buffer, `VkDescriptorSetLayout`, `VkDevice`, `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDescriptorSetLayoutBindingOffsetEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md), [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md).
