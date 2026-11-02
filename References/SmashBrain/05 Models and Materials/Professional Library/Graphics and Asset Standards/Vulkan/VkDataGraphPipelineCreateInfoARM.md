---
title: "VkDataGraphPipelineCreateInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineCreateInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineCreateInfoARM - Structure specifying parameters of a newly created data graph pipeline

## C Specification

The `VkDataGraphPipelineCreateInfoARM` structure is defined as:

```c
typedef struct VkDataGraphPipelineCreateInfoARM {
    VkStructureType                              sType;
    const void*                                  pNext;
    VkPipelineCreateFlags2                       flags;
    VkPipelineLayout                             layout;
    uint32_t                                     resourceInfoCount;
    const VkDataGraphPipelineResourceInfoARM*    pResourceInfos;
} VkDataGraphPipelineCreateInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkPipelineCreateFlagBits2KHR`
    specifying how the pipeline will be generated.
  * `layout` is the description of binding locations used by both the
    pipeline and descriptor sets used with the pipeline.
  * `resourceInfoCount` is the length of the `pResourceInfos` array.
  * `pResourceInfos` is a pointer to an array of
    [VkDataGraphPipelineResourceInfoARM](VkDataGraphPipelineResourceInfoARM.md) structures.

## Description

Applications can create a data graph pipeline entirely from data present in
a pipeline cache.
This is done by including a [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md)
structure in the `pNext` chain.
If the required data is not found in the pipeline cache, creating the data
graph pipeline is not possible and the implementation must fail as
specified by `VK_PIPELINE_CREATE_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT`.

Applications can create a data graph pipeline without providing a pipeline
cache or shader module by invoking one of the models provided by the
implementation.
This is done by including
[VkDataGraphPipelineBuiltinModelCreateInfoQCOM](VkDataGraphPipelineBuiltinModelCreateInfoQCOM.md) in the `pNext`
chain.

When an identifier
or built-in model
is used to create a data graph pipeline, implementations may fail pipeline
creation with `VK_PIPELINE_COMPILE_REQUIRED` for any reason.

The data graph engines for this pipeline can be selected by including a
`VkDataGraphProcessingEngineCreateInfoARM` to the `pNext` chain of
this structure.
Otherwise,
`VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_DEFAULT_ARM` will
be used as the sole data graph engine.

The data graph operations that this pipeline uses must be supported for the
data graph engines selected for this pipeline as retrieved by
[vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md).

### Valid Usage
  * 
    One and only one of the following structures must be included in the
    `pNext` chain:
    * [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md)
    * [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md)
    * [VkDataGraphPipelineBuiltinModelCreateInfoQCOM](VkDataGraphPipelineBuiltinModelCreateInfoQCOM.md)
    * `VkDataGraphPipelineSingleNodeCreateInfoARM`
  * 
    `flags` may only contain
    `VK_PIPELINE_CREATE_2_NO_PROTECTED_ACCESS_BIT_EXT`,
    `VK_PIPELINE_CREATE_2_PROTECTED_ACCESS_ONLY_BIT_EXT`,
    `VK_PIPELINE_CREATE_2_DISABLE_OPTIMIZATION_BIT`,
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_BUFFER_BIT_EXT`,
    `VK_PIPELINE_CREATE_2_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT_KHR` or
    `VK_PIPELINE_CREATE_2_EARLY_RETURN_ON_FAILURE_BIT_KHR`
  * 
    If `flags` contains
    `VK_PIPELINE_CREATE_2_PROTECTED_ACCESS_ONLY_BIT_EXT` then a
    `VkDataGraphPipelineNeuralStatisticsCreateInfoARM` structure must
    not be included in the `pNext` chain.
  * 
    `layout` must have been created with `pushConstantRangeCount`
    equal to 0 and `pPushConstantRanges` equal to `NULL`
  * 
    If the
    [`dataGraphUpdateAfterBind`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraphUpdateAfterBind)
    feature is not enabled, `layout` must not use any
    `VkDescriptorSetLayout` object created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
  * 
    If the
    [`dataGraphDescriptorBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraphDescriptorBuffer)
    feature is not enabled, `flags` must not contain
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If a [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md) structure is
    included in the `pNext` chain and a [resource
    variable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources) is declared in the shader module, the corresponding
    descriptor binding used to create `layout` must have a
    `descriptorType` that corresponds to the type of the
    [resource variable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources)
  * 
    If a [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md)
or a [VkDataGraphPipelineBuiltinModelCreateInfoQCOM](VkDataGraphPipelineBuiltinModelCreateInfoQCOM.md)
    structure is included in the `pNext` chain, then `flags` must
    contain `VK_PIPELINE_CREATE_2_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT`
  * 
    If a [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md)
or a [VkDataGraphPipelineBuiltinModelCreateInfoQCOM](VkDataGraphPipelineBuiltinModelCreateInfoQCOM.md)
    structure is included in the `pNext` chain, then
    `resourceInfoCount` must be 0
  * 
    If `resourceInfoCount` is equal to 0, then `pResourceInfos`
    must equal `NULL`
  * 
    If
neither
    a [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md)
nor a [VkDataGraphPipelineBuiltinModelCreateInfoQCOM](VkDataGraphPipelineBuiltinModelCreateInfoQCOM.md)
    structure
are
    included in the `pNext` chain, then `resourceInfoCount` must be
    greater than 0
  * 
    If the [`dataGraphShaderModule`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraphShaderModule)
    feature is not enabled, a
    [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md) structure must not
    be included in the `pNext` chain
  * 
    If a [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md) structure is
    included in the `pNext` chain and an array
    [resource variable](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-resources) is declared in the shader
    module, the corresponding descriptor binding used to create `layout`
    must have a `descriptorCount` that is greater than or equal to the
    length of the array
  * 
    If the [`pipelineCreationCacheControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineCreationCacheControl) feature is not enabled, `flags`
    must not include
    `VK_PIPELINE_CREATE_2_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT_KHR` or
    `VK_PIPELINE_CREATE_2_EARLY_RETURN_ON_FAILURE_BIT_KHR`
  * 
    The descriptor set layouts in
    [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)::`pSetLayouts` used to create
    `layout` must not include any [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)
    whose descriptor type is `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`
  * 
    If the
    [`pipelineProtectedAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineProtectedAccess)
    feature is not enabled, `flags` must not include
    `VK_PIPELINE_CREATE_2_NO_PROTECTED_ACCESS_BIT_EXT` or
    `VK_PIPELINE_CREATE_2_PROTECTED_ACCESS_ONLY_BIT_EXT`
  * 
    `flags` must not include both
    `VK_PIPELINE_CREATE_2_NO_PROTECTED_ACCESS_BIT_EXT` and
    `VK_PIPELINE_CREATE_2_PROTECTED_ACCESS_ONLY_BIT_EXT`
  * 
    If the `pNext` chain includes a
    [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md) structure, then its
    `pipelineStageCreationFeedbackCount` must be 0
  * 
    If a `VkDataGraphProcessingEngineCreateInfoARM` structure is
    included in the `pNext` chain, each member of
    `pProcessingEngines` must be identical to a
    `VkQueueFamilyDataGraphPropertiesARM`::`engine` retrieved from
    [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md) with the
    `physicalDevice` that was used to create `device`
  * 
    If a `VkDataGraphProcessingEngineCreateInfoARM` structure is not
    included in the `pNext` chain,
    `VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_DEFAULT_ARM`
    must be set in a
    `VkQueueFamilyDataGraphPropertiesARM`::`engine` retrieved from
    [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md) with the
    `physicalDevice` that was used to create `device`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_CREATE_INFO_ARM`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDataGraphPipelineBuiltinModelCreateInfoQCOM](VkDataGraphPipelineBuiltinModelCreateInfoQCOM.md), `VkDataGraphPipelineCompilerControlCreateInfoARM`, [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md), `VkDataGraphPipelineNeuralStatisticsCreateInfoARM`, [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md), [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md), `VkDataGraphPipelineSingleNodeCreateInfoARM`, `VkDataGraphProcessingEngineCreateInfoARM`, [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), or [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkPipelineCreateFlagBits2](VkPipelineCreateFlagBits2.md) values
*  `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  If `resourceInfoCount` is not `0`, `pResourceInfos` must be a valid pointer to an array of `resourceInfoCount` valid [VkDataGraphPipelineResourceInfoARM](VkDataGraphPipelineResourceInfoARM.md) structures

## See Also

reflink:VK_ARM_data_graph, [VkDataGraphPipelineResourceInfoARM](VkDataGraphPipelineResourceInfoARM.md), tlink:VkPipelineCreateFlags2, [VkPipelineLayout](VkPipelineLayout.md), [VkStructureType](VkStructureType.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineCreateInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineBuiltinModelCreateInfoQCOM](VkDataGraphPipelineBuiltinModelCreateInfoQCOM.md), [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md), [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md), [VkDataGraphPipelineResourceInfoARM](VkDataGraphPipelineResourceInfoARM.md), [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkPipelineCreateFlagBits2](VkPipelineCreateFlagBits2.md), [VkPipelineCreationFeedbackCreateInfo](VkPipelineCreationFeedbackCreateInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md), [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md).
