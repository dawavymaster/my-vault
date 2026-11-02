---
title: "VkDescriptorMappingSourceDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorMappingSourceDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorMappingSourceDataEXT - Union descriptor mapping source information

## C Specification

The `VkDescriptorMappingSourceDataEXT` union is defined as:

```c
typedef union VkDescriptorMappingSourceDataEXT {
    VkDescriptorMappingSourceConstantOffsetEXT        constantOffset;
    VkDescriptorMappingSourcePushIndexEXT             pushIndex;
    VkDescriptorMappingSourceIndirectIndexEXT         indirectIndex;
    VkDescriptorMappingSourceIndirectIndexArrayEXT    indirectIndexArray;
    VkDescriptorMappingSourceHeapDataEXT              heapData;
    uint32_t                                          pushDataOffset;
    uint32_t                                          pushAddressOffset;
    VkDescriptorMappingSourceIndirectAddressEXT       indirectAddress;
    VkDescriptorMappingSourceShaderRecordIndexEXT     shaderRecordIndex;
    uint32_t                                          shaderRecordDataOffset;
    uint32_t                                          shaderRecordAddressOffset;
} VkDescriptorMappingSourceDataEXT;
```

## Members

  * `constantOffset` is a
    [VkDescriptorMappingSourceConstantOffsetEXT](VkDescriptorMappingSourceConstantOffsetEXT.md) structure specifying
    the mapping for resources at a constant byte offset into a heap.
  * `pushIndex` is a [VkDescriptorMappingSourcePushIndexEXT](VkDescriptorMappingSourcePushIndexEXT.md)
    structure specifying the mapping for resources at an index into a heap
    sourced from push data.
  * `indirectIndex` is a [VkDescriptorMappingSourceIndirectIndexEXT](VkDescriptorMappingSourceIndirectIndexEXT.md)
    structure specifying the mapping for resources at an index into a heap
    sourced from an address in push data.
  * `indirectIndexArray` is a
    [VkDescriptorMappingSourceIndirectIndexArrayEXT](VkDescriptorMappingSourceIndirectIndexArrayEXT.md) structure
    specifying the mapping for resources to an array of indices into a heap
    sourced from an address in push data.
  * `heapData` is a [VkDescriptorMappingSourceHeapDataEXT](VkDescriptorMappingSourceHeapDataEXT.md) structure
    specifying an offset into heap data for a uniform buffer to map to.
  * `pushDataOffset` is an offset into push data for a uniform buffer to
    map to.
  * `pushAddressOffset` is an offset into push data storing an address
    for a resource to map to.
  * `indirectAddress` is a
    [VkDescriptorMappingSourceIndirectAddressEXT](VkDescriptorMappingSourceIndirectAddressEXT.md) structure specifying
    an address in push data containing another address for a resource to map
    to.
  * `shaderRecordIndex` is a
    [VkDescriptorMappingSourceShaderRecordIndexEXT](VkDescriptorMappingSourceShaderRecordIndexEXT.md) structure specifying
    the mapping for resources at an index into a heap sourced from shader
    record data.
  * `shaderRecordDataOffset` is an offset into shader record data for a
    uniform buffer to map to.
  * `shaderRecordAddressOffset` is an offset into shader record data
    storing an address for a resource to map to.

## Description

## See Also

reflink:VK_EXT_descriptor_heap, [VkDescriptorMappingSourceConstantOffsetEXT](VkDescriptorMappingSourceConstantOffsetEXT.md), [VkDescriptorMappingSourceHeapDataEXT](VkDescriptorMappingSourceHeapDataEXT.md), [VkDescriptorMappingSourceIndirectAddressEXT](VkDescriptorMappingSourceIndirectAddressEXT.md), [VkDescriptorMappingSourceIndirectIndexArrayEXT](VkDescriptorMappingSourceIndirectIndexArrayEXT.md), [VkDescriptorMappingSourceIndirectIndexEXT](VkDescriptorMappingSourceIndirectIndexEXT.md), [VkDescriptorMappingSourcePushIndexEXT](VkDescriptorMappingSourcePushIndexEXT.md), [VkDescriptorMappingSourceShaderRecordIndexEXT](VkDescriptorMappingSourceShaderRecordIndexEXT.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorMappingSourceDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorMappingSourceConstantOffsetEXT](VkDescriptorMappingSourceConstantOffsetEXT.md), [VkDescriptorMappingSourceHeapDataEXT](VkDescriptorMappingSourceHeapDataEXT.md), [VkDescriptorMappingSourceIndirectAddressEXT](VkDescriptorMappingSourceIndirectAddressEXT.md), [VkDescriptorMappingSourceIndirectIndexArrayEXT](VkDescriptorMappingSourceIndirectIndexArrayEXT.md), [VkDescriptorMappingSourceIndirectIndexEXT](VkDescriptorMappingSourceIndirectIndexEXT.md), [VkDescriptorMappingSourcePushIndexEXT](VkDescriptorMappingSourcePushIndexEXT.md), [VkDescriptorMappingSourceShaderRecordIndexEXT](VkDescriptorMappingSourceShaderRecordIndexEXT.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md).
