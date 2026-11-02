---
title: "VkShaderDescriptorSetAndBindingMappingInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkShaderDescriptorSetAndBindingMappingInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkShaderDescriptorSetAndBindingMappingInfoEXT - Structure specifying mappings from shader resources to descriptor heaps

## C Specification

The `VkShaderDescriptorSetAndBindingMappingInfoEXT` structure is defined
as:

```c
typedef struct VkShaderDescriptorSetAndBindingMappingInfoEXT {
    VkStructureType                               sType;
    const void*                                   pNext;
    uint32_t                                      mappingCount;
    const VkDescriptorSetAndBindingMappingEXT*    pMappings;
} VkShaderDescriptorSetAndBindingMappingInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `mappingCount` is the number of elements in `pMappings`.
  * `pMappings` is a pointer to an array of
    [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md) structures specifying mappings
    for a set of descriptors.

## Description

Including this structure in the `pNext` chain of
[VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) will set mappings for the shader
defined by that structure.
Similarly, including this structure in the `pNext` chain of a
[VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md) with a `codeType` of
`VK_SHADER_CODE_TYPE_SPIRV_EXT` will set mappings for that shader.

If this structure is not present, it is equivalent to setting
`mappingCount` to 0.

### Valid Usage
  * 
    Any two elements of `pMappings` must not have the same value of
    `descriptorSet`, an overlapping range specified by
    `firstBinding` and `bindingCount`, and any overlapping bits in
    `resourceMask`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SHADER_DESCRIPTOR_SET_AND_BINDING_MAPPING_INFO_EXT`
*  If `mappingCount` is not `0`, `pMappings` must be a valid pointer to an array of `mappingCount` valid [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md) structures

### Structure Chaining
Extends the structures::
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)
  * [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md)

## See Also

reflink:VK_EXT_descriptor_heap, [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkShaderDescriptorSetAndBindingMappingInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), [VkStructureType](VkStructureType.md).
