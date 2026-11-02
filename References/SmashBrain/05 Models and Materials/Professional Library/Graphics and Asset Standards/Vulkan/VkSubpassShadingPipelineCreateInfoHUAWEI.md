---
title: "VkSubpassShadingPipelineCreateInfoHUAWEI"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkSubpassShadingPipelineCreateInfoHUAWEI

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubpassShadingPipelineCreateInfoHUAWEI - Structure specifying parameters of a newly created subpass shading pipeline

## C Specification

A subpass shading pipeline is a compute pipeline which must be called only
in a subpass of a render pass with work dimensions specified by render area
size.
The subpass shading pipeline shader is a compute shader allowed to access
input attachments specified in the calling subpass.
To create a subpass shading pipeline, call [vkCreateComputePipelines](vkCreateComputePipelines.md)
with `VkSubpassShadingPipelineCreateInfoHUAWEI` in the `pNext` chain
of [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md).

The `VkSubpassShadingPipelineCreateInfoHUAWEI` structure is defined as:

```c
typedef struct VkSubpassShadingPipelineCreateInfoHUAWEI {
    VkStructureType    sType;
    void*              pNext;
    VkRenderPass       renderPass;
    uint32_t           subpass;
} VkSubpassShadingPipelineCreateInfoHUAWEI;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `renderPass` is a handle to a render pass object describing the
    environment in which the pipeline will be used.
    The pipeline must only be used with a render pass instance compatible
    with the one provided.
    See [Render Pass Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-compatibility) for more
    information.
    The implementation must not access this object outside of the duration
    of the command this structure is passed to.
  * `subpass` is the index of the subpass in the render pass where this
    pipeline will be used.

## Description

### Valid Usage
  * 
    `subpass` must be created with
    `VK_PIPELINE_BIND_POINT_SUBPASS_SHADING_HUAWEI` bind point

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SUBPASS_SHADING_PIPELINE_CREATE_INFO_HUAWEI`
*  `renderPass` must be a valid `VkRenderPass` handle

### Structure Chaining
Extends the structure::
  * [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)

## See Also

reflink:VK_HUAWEI_subpass_shading, `VkRenderPass`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassShadingPipelineCreateInfoHUAWEI).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateComputePipelines](vkCreateComputePipelines.md).
