---
title: "VkPipelineBinaryInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineBinaryInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineBinaryInfoKHR - Structure specifying pipeline binaries to use during pipeline creation

## C Specification

The `VkPipelineBinaryInfoKHR` structure is defined as:

```c
typedef struct VkPipelineBinaryInfoKHR {
    VkStructureType               sType;
    const void*                   pNext;
    uint32_t                      binaryCount;
    const VkPipelineBinaryKHR*    pPipelineBinaries;
} VkPipelineBinaryInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `binaryCount` is the number of elements in the
    `pPipelineBinaries` array.
  * `pPipelineBinaries` is a pointer to an array of
    [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md) handles.

## Description

If a `VkPipelineBinaryInfoKHR` structure with a `binaryCount`
greater than 0 is included in the `pNext` chain of any
stext:Vk*PipelineCreateInfo structure when creating a pipeline,
implementations must use the data in `pPipelineBinaries` instead of
recalculating it.
Any shader module identifiers, shader modules, or chained
[VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structures declared in
[VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) instances are ignored.
Any [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md) in the `pNext`
chains of [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) instances are ignored.

If this structure is not included in the `pNext` chain, it is equivalent
to specifying this structure with a `binaryCount` of `0`.

### Valid Usage
  * 
    `binaryCount` and the order of the elements in
    `pPipelineBinaries` must exactly match that returned by
    [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md) for the matching
    stext:Vk*PipelineCreateInfo structure and its `pNext` chain,
    ignoring the presence of the `VkPipelineBinaryInfoKHR` structure,
    the presence of the `VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR`
    flag, and absence of any shader module identifiers, shader modules, or
    [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structures, for the same
    [global pipeline key](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#global-pipeline-key), from either:
    * [VkPipelineBinaryCreateInfoKHR](VkPipelineBinaryCreateInfoKHR.md)::`pPipelineCreateInfo`, or
    * [VkPipelineBinaryCreateInfoKHR](VkPipelineBinaryCreateInfoKHR.md)::`pipeline`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_BINARY_INFO_KHR`
*  If `binaryCount` is not `0`, `pPipelineBinaries` must be a valid pointer to an array of `binaryCount` valid [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md) handles

### Structure Chaining
Extends the structures::
  * [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)

## See Also

reflink:VK_KHR_pipeline_binary, [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineBinaryInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPipelineBinaryCreateInfoKHR](VkPipelineBinaryCreateInfoKHR.md), [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkShaderDescriptorSetAndBindingMappingInfoEXT](VkShaderDescriptorSetAndBindingMappingInfoEXT.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md).
