---
title: "VkPipelineVertexInputStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# VkPipelineVertexInputStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineVertexInputStateCreateInfo - Structure specifying parameters of a newly created pipeline vertex input state

## C Specification

The `VkPipelineVertexInputStateCreateInfo` structure is defined as:

```c
typedef struct VkPipelineVertexInputStateCreateInfo {
    VkStructureType                             sType;
    const void*                                 pNext;
    VkPipelineVertexInputStateCreateFlags       flags;
    uint32_t                                    vertexBindingDescriptionCount;
    const VkVertexInputBindingDescription*      pVertexBindingDescriptions;
    uint32_t                                    vertexAttributeDescriptionCount;
    const VkVertexInputAttributeDescription*    pVertexAttributeDescriptions;
} VkPipelineVertexInputStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `vertexBindingDescriptionCount` is the number of vertex binding
    descriptions provided in `pVertexBindingDescriptions`.
  * `pVertexBindingDescriptions` is a pointer to an array of
    `VkVertexInputBindingDescription` structures.
  * `vertexAttributeDescriptionCount` is the number of vertex attribute
    descriptions provided in `pVertexAttributeDescriptions`.
  * `pVertexAttributeDescriptions` is a pointer to an array of
    [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md) structures.

## Description

### Valid Usage
  * 
    `vertexBindingDescriptionCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputBindings`
  * 
    `vertexAttributeDescriptionCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxVertexInputAttributes`
  * 
    For every `binding` specified by each element of
    `pVertexAttributeDescriptions`, a
    `VkVertexInputBindingDescription` must exist in
    `pVertexBindingDescriptions` with the same value of `binding`
  * 
    All elements of `pVertexBindingDescriptions` must describe distinct
    binding numbers
  * 
    All elements of `pVertexAttributeDescriptions` must describe
    distinct attribute locations

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_VERTEX_INPUT_STATE_CREATE_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`
*  If `vertexBindingDescriptionCount` is not `0`, `pVertexBindingDescriptions` must be a valid pointer to an array of `vertexBindingDescriptionCount` valid `VkVertexInputBindingDescription` structures
*  If `vertexAttributeDescriptionCount` is not `0`, `pVertexAttributeDescriptions` must be a valid pointer to an array of `vertexAttributeDescriptionCount` valid [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md) structures

## See Also

reflink:VK_VERSION_1_0, [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md), tlink:VkPipelineVertexInputStateCreateFlags, [VkStructureType](VkStructureType.md), [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md), `VkVertexInputBindingDescription`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineVertexInputStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineVertexInputDivisorStateCreateInfo](VkPipelineVertexInputDivisorStateCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md).
