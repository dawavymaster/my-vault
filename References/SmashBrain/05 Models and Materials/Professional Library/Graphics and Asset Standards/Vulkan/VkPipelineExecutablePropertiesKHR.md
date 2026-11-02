---
title: "VkPipelineExecutablePropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineExecutablePropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineExecutablePropertiesKHR - Structure describing a pipeline executable

## C Specification

The `VkPipelineExecutablePropertiesKHR` structure is defined as:

```c
typedef struct VkPipelineExecutablePropertiesKHR {
    VkStructureType       sType;
    void*                 pNext;
    VkShaderStageFlags    stages;
    char                  name[VK_MAX_DESCRIPTION_SIZE];
    char                  description[VK_MAX_DESCRIPTION_SIZE];
    uint32_t              subgroupSize;
} VkPipelineExecutablePropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stages` is a bitmask of zero or more [VkShaderStageFlagBits](VkShaderStageFlagBits.md)
    indicating which shader stages (if any) were principally used as inputs
    to compile this pipeline executable.
  * `name` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a short human
    readable name for this pipeline executable.
  * `description` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a human readable
    description for this pipeline executable.
  * `subgroupSize` is the subgroup size with which this pipeline
    executable is dispatched.

## Description

Not all implementations have a 1:1 mapping between shader stages and
pipeline executables and some implementations may reduce a given shader
stage to fixed function hardware programming such that no pipeline
executable is available.
No guarantees are provided about the mapping between shader stages and
pipeline executables and `stages` should be considered a best effort
hint.
Because the application cannot rely on the `stages` field to provide an
exact description, `name` and `description` provide a human readable
name and description which more accurately describes the given pipeline
executable.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_EXECUTABLE_PROPERTIES_KHR`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_pipeline_executable_properties, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), [vkGetPipelineExecutablePropertiesKHR](vkGetPipelineExecutablePropertiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineExecutablePropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [vkGetPipelineExecutablePropertiesKHR](vkGetPipelineExecutablePropertiesKHR.md).
