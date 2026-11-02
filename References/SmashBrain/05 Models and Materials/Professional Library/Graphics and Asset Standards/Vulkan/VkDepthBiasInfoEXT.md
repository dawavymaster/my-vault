---
title: "VkDepthBiasInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkDepthBiasInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDepthBiasInfoEXT - Structure specifying depth bias parameters

## C Specification

The `VkDepthBiasInfoEXT` structure is defined as:

```c
typedef struct VkDepthBiasInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    float              depthBiasConstantFactor;
    float              depthBiasClamp;
    float              depthBiasSlopeFactor;
} VkDepthBiasInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `depthBiasConstantFactor` is a scalar factor controlling the
    constant depth value added to each fragment.
  * `depthBiasClamp` is the maximum (or minimum) depth bias of a
    fragment.
  * `depthBiasSlopeFactor` is a scalar factor applied to a fragment's
    slope in depth bias calculations.

## Description

If `pNext` does not contain a `VkDepthBiasRepresentationInfoEXT`
structure, then this command is equivalent to including a
`VkDepthBiasRepresentationInfoEXT` with `depthBiasExact` set to
`VK_FALSE` and `depthBiasRepresentation` set to
`VK_DEPTH_BIAS_REPRESENTATION_LEAST_REPRESENTABLE_VALUE_FORMAT_EXT`.

### Valid Usage
  * 
    If the [`depthBiasClamp`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-depthBiasClamp) feature is not
    enabled, `depthBiasClamp` must be `0.0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEPTH_BIAS_INFO_EXT`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkDepthBiasRepresentationInfoEXT`
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_EXT_depth_bias_control, [VkStructureType](VkStructureType.md), `vkCmdSetDepthBias2EXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDepthBiasInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
