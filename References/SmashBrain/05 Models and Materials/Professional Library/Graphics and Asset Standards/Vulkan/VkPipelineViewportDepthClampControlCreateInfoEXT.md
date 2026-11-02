---
title: "VkPipelineViewportDepthClampControlCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineViewportDepthClampControlCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineViewportDepthClampControlCreateInfoEXT - Structure specifying parameters of a newly created pipeline depth clamp control state

## C Specification

The `VkPipelineViewportDepthClampControlCreateInfoEXT` structure is
defined as:

```c
typedef struct VkPipelineViewportDepthClampControlCreateInfoEXT {
    VkStructureType                sType;
    const void*                    pNext;
    VkDepthClampModeEXT            depthClampMode;
    const VkDepthClampRangeEXT*    pDepthClampRange;
} VkPipelineViewportDepthClampControlCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `depthClampMode` determines how the clamp range is determined for
    each viewport.
  * `pDepthClampRange` sets the depth clamp range for all viewports if
    `depthClampMode` is
    `VK_DEPTH_CLAMP_MODE_USER_DEFINED_RANGE_EXT`.

## Description

This structure extends [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md) and specifies
the depth clamp range used in the pipeline.
If this structure is not provided in the `pNext` chain then
`depthClampMode` defaults to
`VK_DEPTH_CLAMP_MODE_VIEWPORT_RANGE_EXT`.

### Valid Usage
  * 
    If `depthClampMode` is
    `VK_DEPTH_CLAMP_MODE_USER_DEFINED_RANGE_EXT`, and the pipeline is
    not created with `VK_DYNAMIC_STATE_DEPTH_CLAMP_RANGE_EXT`, then
    `pDepthClampRange` must be a valid pointer to a valid
    `VkDepthClampRangeEXT` structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_VIEWPORT_DEPTH_CLAMP_CONTROL_CREATE_INFO_EXT`
*  `depthClampMode` must be a valid `VkDepthClampModeEXT` value
*  If `pDepthClampRange` is not `NULL`, `pDepthClampRange` must be a valid pointer to a valid `VkDepthClampRangeEXT` structure

### Structure Chaining
Extends the structure::
  * [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)

## See Also

reflink:VK_EXT_depth_clamp_control, `VkDepthClampModeEXT`, `VkDepthClampRangeEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineViewportDepthClampControlCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), [VkStructureType](VkStructureType.md).
