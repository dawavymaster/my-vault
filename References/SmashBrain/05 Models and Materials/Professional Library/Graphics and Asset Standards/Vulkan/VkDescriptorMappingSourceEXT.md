---
title: "VkDescriptorMappingSourceEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorMappingSourceEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorMappingSourceEXT - Specifies the mapping source for a shader binding

## C Specification

The possible mapping sources for a shader binding are:

```c
typedef enum VkDescriptorMappingSourceEXT {
    VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_CONSTANT_OFFSET_EXT = 0,
    VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_PUSH_INDEX_EXT = 1,
    VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT = 2,
    VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT = 3,
    VK_DESCRIPTOR_MAPPING_SOURCE_RESOURCE_HEAP_DATA_EXT = 4,
    VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_DATA_EXT = 5,
    VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT = 6,
    VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT = 7,
  // Provided by VK_EXT_descriptor_heap with VK_KHR_ray_tracing_pipeline or VK_NV_ray_tracing
    VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT = 8,
  // Provided by VK_EXT_descriptor_heap with VK_KHR_ray_tracing_pipeline or VK_NV_ray_tracing
    VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_DATA_EXT = 9,
  // Provided by VK_EXT_descriptor_heap with VK_KHR_ray_tracing_pipeline or VK_NV_ray_tracing
    VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT = 10,
} VkDescriptorMappingSourceEXT;
```

## Description

  * `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_CONSTANT_OFFSET_EXT`
    specifies that the resource will be backed by a descriptor from the heap
    at a constant index.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_PUSH_INDEX_EXT` specifies
    that the resource will be backed by a descriptor from the heap at an
    index sourced from push data, added to a constant index.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_EXT`
    specifies that the resource will be backed by a descriptor from the heap
    at an index sourced from an address in push data, added to a constant
    index.
    If the mapping is an array, the array will be mapped to a base offset in
    indirect memory, and subsequent elements are mapped as offsets to that
    base.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_INDIRECT_INDEX_ARRAY_EXT`
    specifies that the resource will be backed by a descriptor from the heap
    at an index sourced from an address in push data, added to a constant
    index.
    If the mapping is an array, each array element will be mapped to a
    separate index in indirect memory.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_RESOURCE_HEAP_DATA_EXT` specifies that
    the resource will be backed by heap data directly.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_DATA_EXT` specifies that the
    resource will be backed by push data directly.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_PUSH_ADDRESS_EXT` specifies that the
    resource will be backed by an address in push data.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_INDIRECT_ADDRESS_EXT` specifies that
    the resource will be backed by an address sourced via another address in
    push data.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_HEAP_WITH_SHADER_RECORD_INDEX_EXT`
    specifies that the resource will be backed by a descriptor from the heap
    at an index sourced from shader record data, added to a constant index.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_DATA_EXT` specifies that
    the resource will be backed by shader record data directly.
  * `VK_DESCRIPTOR_MAPPING_SOURCE_SHADER_RECORD_ADDRESS_EXT` specifies
    that the resource will be backed by an address in shader record data.

## See Also

reflink:VK_EXT_descriptor_heap, [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorMappingSourceEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md).
