---
title: "VkDescriptorMappingSourceIndirectIndexEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorMappingSourceIndirectIndexEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorMappingSourceIndirectIndexEXT - Structure specifying mapping resources to a heap index in indirect data

## C Specification

The `VkDescriptorMappingSourceIndirectIndexEXT` structure is defined as:

```c
typedef struct VkDescriptorMappingSourceIndirectIndexEXT {
    uint32_t                      heapOffset;
    uint32_t                      pushOffset;
    uint32_t                      addressOffset;
    uint32_t                      heapIndexStride;
    uint32_t                      heapArrayStride;
    const VkSamplerCreateInfo*    pEmbeddedSampler;
    VkBool32                      useCombinedImageSamplerIndex;
    uint32_t                      samplerHeapOffset;
    uint32_t                      samplerPushOffset;
    uint32_t                      samplerAddressOffset;
    uint32_t                      samplerHeapIndexStride;
    uint32_t                      samplerHeapArrayStride;
} VkDescriptorMappingSourceIndirectIndexEXT;
```

## Members

  * `heapOffset` is a constant byte offset added to the heap address for
    the mapped resource or sampler.
  * `pushOffset` is an offset into push data where the indirect address
    will be.
  * `addressOffset` is an index into the address in push data where an
    index into the heap for the mapped resource will be retrieved.
  * `heapIndexStride` is a constant byte stride that multiplies the
    index in indirect data.
  * `heapArrayStride` is a constant byte stride that multiplies the
    shader binding and array index.
  * `pEmbeddedSampler` is an optional [VkSamplerCreateInfo](VkSamplerCreateInfo.md)
    structure specifying a sampler to embed into the shader, in place of
    looking the sampler up in a heap.
  * `useCombinedImageSamplerIndex` specifies whether the generated index
    value will be decoded as two packed indices if the mapped resource is an
    `OpTypeSampledImage`.
  * `samplerHeapOffset` is used only when mapping a combined image
    sampler, used in place of `heapOffset` to retrieve the sampler.
  * `samplerPushOffset` is used only when mapping a combined image
    sampler, used in place of `pushOffset` to retrieve the sampler.
  * `samplerAddressOffset` is used only when mapping a combined image
    sampler, used in place of `addressOffset` to retrieve the sampler.
  * `samplerHeapIndexStride` is used only when mapping a combined image
    sampler, used in place of `heapIndexStride` to retrieve the sampler.
  * `samplerHeapArrayStride` is used only when mapping a combined image
    sampler, used in place of `heapArrayStride` to retrieve the sampler.

## Description

Resources using this mapping will be backed by a descriptor in the heap, at
an offset calculated as

  {empty}:: $uint32_t \*indirectAddress =
            ((VkDeviceAddress*)pPushData)[pushOffset/8]$
  {empty}:: $indirectIndex = indirectAddress[(addressOffset / 4)]$
  {empty}:: $shaderIndex = (Binding - firstBinding) {plus} arrayIndex$
  {empty}:: $offset = heapOffset {plus} (indirectIndex {times}
            heapIndexStride) {plus} (shaderIndex {times} heapArrayStride)$

where $Binding$ is the binding value in the shader, $arrayIndex$ is
the index into the array if the shader binding is declared as an array, and
$pPushData$ is the total set of push data specified by
[vkCmdPushDataEXT](vkCmdPushDataEXT.md).
The value of the address in push data must be a multiple of 4.
Index reads through $indirectAddress$ are performed as non-volatile
uniform buffer reads, and can be synchronized using
`VK_ACCESS_2_UNIFORM_READ_BIT`.
The value in memory must remain static while any shader invocation using
this mapping is in flight to avoid a data race.

If the mapped resource is a `OpTypeSampledImage`, $offset$ is instead
calculated for the sampler as

  {empty}:: $uint32_t \*samplerIndirectAddress =
            ((VkDeviceAddress*)pPushData)[samplerPushOffset/8]$
  {empty}:: $samplerIndirectIndex =
            samplerIndirectAddress[(samplerAddressOffset / 4)]$
  {empty}:: $offset = samplerHeapOffset {plus} (samplerIndirectIndex
            {times} samplerHeapIndexStride) {plus} (shaderIndex {times}
            samplerHeapArrayStride)$

If `useCombinedImageSamplerIndex` is `VK_TRUE`, and the mapped
resource is a `OpTypeSampledImage`, $indirectIndex$ and
$samplerIndirectIndex$ in the above equations are instead calculated as

  {empty}:: $indirectIndex = indirectAddress[addressOffset/4] & 0xFFFFF$
  {empty}:: $samplerIndirectIndex = indirectAddress[addressOffset/4] >>
            20) & 0xFFF$

If the mapped resource is a `OpTypeSampler` or `OpTypeSampledImage`,
and `pEmbeddedSampler` is not `NULL`, the specified embedded sampler
will be used rather than accessing the sampler heap.

### Valid Usage
  * 
    `pushOffset` must be a multiple of 8
  * 
    `pushOffset` must be less than or equal to
    $`maxPushDataSize` - 8$
  * 
    `addressOffset` must be a multiple of 4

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

reflink:VK_EXT_descriptor_heap, `VkBool32`, [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorMappingSourceIndirectIndexEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkDescriptorMappingSourceDataEXT](VkDescriptorMappingSourceDataEXT.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkSamplerCreateInfo](VkSamplerCreateInfo.md), [vkCmdPushDataEXT](vkCmdPushDataEXT.md).
