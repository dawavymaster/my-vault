---
title: "VkPipelineShaderStageRequiredSubgroupSizeCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineShaderStageRequiredSubgroupSizeCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPipelineShaderStageRequiredSubgroupSizeCreateInfo - Structure specifying the required subgroup size of a newly created pipeline shader stage

## C Specification

The `VkPipelineShaderStageRequiredSubgroupSizeCreateInfo` structure is
defined as:

```c
typedef struct VkPipelineShaderStageRequiredSubgroupSizeCreateInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           requiredSubgroupSize;
} VkPipelineShaderStageRequiredSubgroupSizeCreateInfo;
```

```c
typedef VkPipelineShaderStageRequiredSubgroupSizeCreateInfo VkPipelineShaderStageRequiredSubgroupSizeCreateInfoEXT;

```

```c
typedef VkPipelineShaderStageRequiredSubgroupSizeCreateInfo VkShaderRequiredSubgroupSizeCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `requiredSubgroupSize` is an unsigned integer value specifying the
    required subgroup size for the newly created pipeline shader stage.

## Description

If a `VkPipelineShaderStageRequiredSubgroupSizeCreateInfo` structure is
included in the `pNext` chain of [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md),
it specifies that the pipeline shader stage being compiled has a required
subgroup size.

If a `VkShaderRequiredSubgroupSizeCreateInfoEXT` structure is included
in the `pNext` chain of [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), it specifies that
the shader being compiled has a required subgroup size.

### Valid Usage
  * 
    `requiredSubgroupSize` must be a power-of-two integer
  * 
    `requiredSubgroupSize` must be greater than or equal to
    [`minSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minSubgroupSize)
  * 
    `requiredSubgroupSize` must be less than or equal to
    [`maxSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSubgroupSize)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_REQUIRED_SUBGROUP_SIZE_CREATE_INFO`

### Structure Chaining
Extends the structures::
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)
  * [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md)

## See Also

reflink:VK_EXT_shader_object, reflink:VK_EXT_subgroup_size_control, reflink:VK_VERSION_1_3, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineShaderStageRequiredSubgroupSizeCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), [VkStructureType](VkStructureType.md).
