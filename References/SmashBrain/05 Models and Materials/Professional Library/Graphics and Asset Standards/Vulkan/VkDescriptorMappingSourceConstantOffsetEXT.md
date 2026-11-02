---
title: "VkDescriptorMappingSourceConstantOffsetEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorMappingSourceConstantOffsetEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorMappingSourceConstantOffsetEXT - Structure specifying mapping resources to a constant heap index

## C Specification

The `VkDescriptorMappingSourceConstantOffsetEXT` structure is defined
as:

```c
typedef struct VkDescriptorMappingSourceConstantOffsetEXT {
    uint32_t                      heapOffset;
    uint32_t                      heapArrayStride;
    const VkSamplerCreateInfo*    pEmbeddedSampler;
    uint32_t                      samplerHeapOffset;
    uint32_t                      samplerHeapArrayStride;
} VkDescriptorMappingSourceConstantOffsetEXT;
```

## Members

  * `heapOffset` is a constant byte offset added to the heap address for
    the mapped resource or sampler.
  * `heapArrayStride` is a constant byte stride that multiplies the
    shader binding and array index.
  * `pEmbeddedSampler` is an optional [VkSamplerCreateInfo](VkSamplerCreateInfo.md)
    structure specifying a sampler to embed into the shader, in place of
    looking the sampler up in a heap.
  * `samplerHeapOffset` is used only when mapping a combined image
    sampler, used in place of `heapOffset` to retrieve the sampler.
  * `samplerHeapArrayStride` is used only when mapping a combined image
    sampler, used in place of `heapArrayStride` to retrieve the sampler.

## Description

Resources using this mapping will be backed by a descriptor in the heap, at
an offset calculated as

  {empty}:: $shaderIndex = (Binding - `firstBinding`) {plus}
            arrayIndex$
  {empty}:: $offset = heapOffset {plus} (shaderIndex * heapArrayStride)$

where $Binding$ is the binding value in the shader, $arrayIndex$ is
the index into the array if the shader binding is declared as an array.

If the mapped resource is a `OpTypeSampledImage`, $offset$ is instead
calculated for the sampler as

  {empty}:: $offset = samplerHeapOffset {plus} (shaderIndex *
            samplerHeapArrayStride)$

If the mapped resource is a `OpTypeSampler` or `OpTypeSampledImage`,
and `pEmbeddedSampler` is not `NULL`, the specified embedded sampler
will be used rather than accessing the sampler heap.

### Valid Usage

  * 
    If `pEmbeddedSampler` is a valid pointer to a
    [VkSamplerCreateInfo](VkSamplerCreateInfo.md), its `borderColor` must not be
    `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` or
    `VK_BORDER_COLOR_INT_CUSTOM_EXT`
  * 
    If `pEmbeddedSampler` is a valid pointer to a
    [VkSamplerCreateInfo](VkSamplerCreateInfo.md), and there is a
    [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md) structure in its `pNext` chain,
    its `objectType` must be `VK_OBJECT_TYPE_UNKNOWN`
  * 
    If `pEmbeddedSampler` is a valid pointer to a
    [VkSamplerCreateInfo](VkSamplerCreateInfo.md), the [VkSamplerCreateInfo](VkSamplerCreateInfo.md)::`pNext`
    chain must not contain [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md)

### Valid Usage (Implicit)
*  If `pEmbeddedSampler` is not `NULL`, `pEmbeddedSampler` must be a valid pointer to a valid [VkSamplerCreateInfo](VkSamplerCreateInfo.md) structure

## See Also

reflink:VK_EXT_descriptor_heap, [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorMappingSourceConstantOffsetEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md).
