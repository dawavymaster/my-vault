---
title: "VkGraphicsPipelineLibraryCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkGraphicsPipelineLibraryCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGraphicsPipelineLibraryCreateInfoEXT - Structure specifying the subsets of the graphics pipeline being compiled

## C Specification

The `VkGraphicsPipelineLibraryCreateInfoEXT` structure is defined as:

```c
typedef struct VkGraphicsPipelineLibraryCreateInfoEXT {
    VkStructureType                      sType;
    const void*                          pNext;
    VkGraphicsPipelineLibraryFlagsEXT    flags;
} VkGraphicsPipelineLibraryCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkGraphicsPipelineLibraryFlagBitsEXT`
    specifying the subsets of the graphics pipeline that are being compiled.

## Description

If a `VkGraphicsPipelineLibraryCreateInfoEXT` structure is included in
the `pNext` chain of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), it specifies
the [subsets of the graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets) being
created, excluding any subsets from linked pipeline libraries.
If the pipeline is created with pipeline libraries, state from those
libraries is aggregated with said subset.

If this structure is omitted, and either
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`flags` includes
`VK_PIPELINE_CREATE_LIBRARY_BIT_KHR` or the
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pNext` chain includes a
`VkPipelineLibraryCreateInfoKHR` structure with a `libraryCount`
greater than `0`, it is as if `flags` is `0`.
Otherwise if this structure is omitted, it is as if `flags` includes all
possible subsets of the graphics pipeline (i.e. a
[complete graphics pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-complete)).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GRAPHICS_PIPELINE_LIBRARY_CREATE_INFO_EXT`
*  `flags` must be a valid combination of `VkGraphicsPipelineLibraryFlagBitsEXT` values

### Structure Chaining
Extends the structure::
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_EXT_graphics_pipeline_library, tlink:VkGraphicsPipelineLibraryFlagsEXT, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGraphicsPipelineLibraryCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkStructureType](VkStructureType.md).
