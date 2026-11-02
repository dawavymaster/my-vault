---
title: "VkDescriptorMappingSourceHeapDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorMappingSourceHeapDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorMappingSourceHeapDataEXT - Structure specifying mapping a uniform buffer to heap data

## C Specification

The `VkDescriptorMappingSourceHeapDataEXT` structure is defined as:

```c
typedef struct VkDescriptorMappingSourceHeapDataEXT {
    uint32_t    heapOffset;
    uint32_t    pushOffset;
} VkDescriptorMappingSourceHeapDataEXT;
```

## Members

  * `heapOffset` is a constant byte offset added to the heap address for
    the mapped buffer.
  * `pushOffset` is an index into push data where an additional offset
    into the heap for the mapped resource will be retrieved.

## Description

Uniform buffers using this mapping will be backed directly by data in the
heap.
Accessing data in the uniform buffer at an offset of $shaderOffset$ in
the shader will access heap data at an offset equal to

  {empty}:: $offset = shaderOffset {plus} heapOffset {plus}
            ((uint32_t*)pPushData)[pushOffset/4]$

where $pPushData$ is the total set of push data specified by
[vkCmdPushDataEXT](vkCmdPushDataEXT.md).
Shader reads through the heap mapped in this way are performed according to
the mapped resource.

### Valid Usage
  * 
    `heapOffset` must be a multiple of
    [`minUniformBufferOffsetAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minUniformBufferOffsetAlignment)
  * 
    `pushOffset` must be a multiple of 4
  * 
    `pushOffset` must be less than or equal to
    $`maxPushDataSize` - 4$

## See Also

reflink:VK_EXT_descriptor_heap, [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorMappingSourceHeapDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md), [vkCmdPushDataEXT](vkCmdPushDataEXT.md).
