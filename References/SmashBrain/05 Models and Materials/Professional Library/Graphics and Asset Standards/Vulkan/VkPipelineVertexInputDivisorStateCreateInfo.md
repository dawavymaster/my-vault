---
title: "VkPipelineVertexInputDivisorStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc"
license: "CC-BY-4.0"
---

# VkPipelineVertexInputDivisorStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fxvertex.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineVertexInputDivisorStateCreateInfo - Structure specifying vertex attributes assignment during instanced rendering

## C Specification

If the [`vertexAttributeInstanceRateDivisor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-vertexAttributeInstanceRateDivisor) feature is enabled and the
`pNext` chain of [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md) includes a
`VkPipelineVertexInputDivisorStateCreateInfo` structure, then that
structure controls how vertex attributes are assigned to an instance when
instanced rendering is enabled.

The `VkPipelineVertexInputDivisorStateCreateInfo` structure is defined
as:

```c
typedef struct VkPipelineVertexInputDivisorStateCreateInfo {
    VkStructureType                                  sType;
    const void*                                      pNext;
    uint32_t                                         vertexBindingDivisorCount;
    const VkVertexInputBindingDivisorDescription*    pVertexBindingDivisors;
} VkPipelineVertexInputDivisorStateCreateInfo;
```

```c
typedef VkPipelineVertexInputDivisorStateCreateInfo VkPipelineVertexInputDivisorStateCreateInfoKHR;

```

```c
typedef VkPipelineVertexInputDivisorStateCreateInfo VkPipelineVertexInputDivisorStateCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vertexBindingDivisorCount` is the number of elements in the
    `pVertexBindingDivisors` array.
  * `pVertexBindingDivisors` is a pointer to an array of
    [VkVertexInputBindingDivisorDescription](VkVertexInputBindingDivisorDescription.md) structures specifying the
    divisor value for each binding.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_VERTEX_INPUT_DIVISOR_STATE_CREATE_INFO`
*  `pVertexBindingDivisors` must be a valid pointer to an array of `vertexBindingDivisorCount` [VkVertexInputBindingDivisorDescription](VkVertexInputBindingDivisorDescription.md) structures
*  `vertexBindingDivisorCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md)

## See Also

reflink:VK_EXT_vertex_attribute_divisor, reflink:VK_KHR_vertex_attribute_divisor, reflink:VK_VERSION_1_4, [VkStructureType](VkStructureType.md), [VkVertexInputBindingDivisorDescription](VkVertexInputBindingDivisorDescription.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineVertexInputDivisorStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVertexInputBindingDivisorDescription](VkVertexInputBindingDivisorDescription.md).
