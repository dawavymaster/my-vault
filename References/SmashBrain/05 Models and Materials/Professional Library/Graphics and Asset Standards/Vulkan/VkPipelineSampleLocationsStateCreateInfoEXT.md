---
title: "VkPipelineSampleLocationsStateCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineSampleLocationsStateCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineSampleLocationsStateCreateInfoEXT - Structure specifying sample locations for a pipeline

## C Specification

Applications can also control the sample locations used for rasterization.

If the `pNext` chain of the [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)
structure specified at pipeline creation time includes a
`VkPipelineSampleLocationsStateCreateInfoEXT` structure, then that
structure controls the sample locations used when rasterizing primitives
with the pipeline.

The `VkPipelineSampleLocationsStateCreateInfoEXT` structure is defined
as:

```c
typedef struct VkPipelineSampleLocationsStateCreateInfoEXT {
    VkStructureType             sType;
    const void*                 pNext;
    VkBool32                    sampleLocationsEnable;
    VkSampleLocationsInfoEXT    sampleLocationsInfo;
} VkPipelineSampleLocationsStateCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `sampleLocationsEnable` controls whether custom sample locations are
    used.
    If `sampleLocationsEnable` is `VK_FALSE`, the default sample
    locations are used and the values specified in `sampleLocationsInfo`
    are ignored.
  * `sampleLocationsInfo` is the sample locations to use during
    rasterization if `sampleLocationsEnable` is `VK_TRUE` and the
    graphics pipeline is not created with
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT`.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_SAMPLE_LOCATIONS_STATE_CREATE_INFO_EXT`
*  `sampleLocationsInfo` must be a valid [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md) structure

### Structure Chaining
Extends the structure::
  * [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md)

## See Also

reflink:VK_EXT_sample_locations, `VkBool32`, [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineSampleLocationsStateCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineMultisampleStateCreateInfo](VkPipelineMultisampleStateCreateInfo.md), [VkSampleLocationsInfoEXT](VkSampleLocationsInfoEXT.md), [VkStructureType](VkStructureType.md).
