---
title: "VkPipelineRasterizationStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineRasterizationStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineRasterizationStateCreateInfo - Structure specifying parameters of a newly created pipeline rasterization state

## C Specification

The `VkPipelineRasterizationStateCreateInfo` structure is defined as:

```c
typedef struct VkPipelineRasterizationStateCreateInfo {
    VkStructureType                            sType;
    const void*                                pNext;
    VkPipelineRasterizationStateCreateFlags    flags;
    VkBool32                                   depthClampEnable;
    VkBool32                                   rasterizerDiscardEnable;
    VkPolygonMode                              polygonMode;
    VkCullModeFlags                            cullMode;
    VkFrontFace                                frontFace;
    VkBool32                                   depthBiasEnable;
    float                                      depthBiasConstantFactor;
    float                                      depthBiasClamp;
    float                                      depthBiasSlopeFactor;
    float                                      lineWidth;
} VkPipelineRasterizationStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `depthClampEnable` controls whether to clamp the fragment's depth
    values as described in [Depth Test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth).
    If the pipeline is not created with
    `VkPipelineRasterizationDepthClipStateCreateInfoEXT` present then
    enabling depth clamp will also disable clipping primitives to the z
    planes of the frustum as described in [Primitive Clipping](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vertexpostproc-clipping).
    Otherwise depth clipping is controlled by the state set in
    `VkPipelineRasterizationDepthClipStateCreateInfoEXT`.
  * `rasterizerDiscardEnable` controls whether primitives are discarded
    immediately before the rasterization stage.
  * `polygonMode` is the triangle rendering mode.
    See [VkPolygonMode](VkPolygonMode.md).
  * `cullMode` is the triangle facing direction used for primitive
    culling.
    See `VkCullModeFlagBits`.
  * `frontFace` is a [VkFrontFace](VkFrontFace.md) value specifying the front-facing
    triangle orientation to be used for culling.
  * `depthBiasEnable` controls whether to bias fragment depth values.
  * `depthBiasConstantFactor` is a scalar factor controlling the
    constant depth value added to each fragment.
  * `depthBiasClamp` is the maximum (or minimum) depth bias of a
    fragment.
  * `depthBiasSlopeFactor` is a scalar factor applied to a fragment's
    slope in depth bias calculations.
  * `lineWidth` is the width of rasterized line segments.

## Description

The application can also add a
[VkPipelineRasterizationStateRasterizationOrderAMD](VkPipelineRasterizationStateRasterizationOrderAMD.md) structure to the
`pNext` chain of a `VkPipelineRasterizationStateCreateInfo`
structure.
This structure enables selecting the rasterization order to use when
rendering with the corresponding graphics pipeline as described in
[Rasterization Order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-order).

### Valid Usage
  * 
    If the [`depthClamp`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-depthClamp) feature is not enabled,
    `depthClampEnable` must be `VK_FALSE`
  * 
    If the [`fillModeNonSolid`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fillModeNonSolid) feature is
    not enabled, `polygonMode` must be `VK_POLYGON_MODE_FILL`
or `VK_POLYGON_MODE_FILL_RECTANGLE_NV`
  * 
    If the ``VK_NV_fill_rectangle`` extension is not enabled,
    `polygonMode` must not be `VK_POLYGON_MODE_FILL_RECTANGLE_NV`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`pointPolygons`
    is `VK_FALSE`, and `rasterizerDiscardEnable` is `VK_FALSE`,
    `polygonMode` must not be `VK_POLYGON_MODE_POINT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_RASTERIZATION_STATE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkDepthBiasRepresentationInfoEXT`, [VkPipelineRasterizationConservativeStateCreateInfoEXT](VkPipelineRasterizationConservativeStateCreateInfoEXT.md), `VkPipelineRasterizationDepthClipStateCreateInfoEXT`, [VkPipelineRasterizationLineStateCreateInfo](VkPipelineRasterizationLineStateCreateInfo.md), [VkPipelineRasterizationProvokingVertexStateCreateInfoEXT](VkPipelineRasterizationProvokingVertexStateCreateInfoEXT.md), [VkPipelineRasterizationStateRasterizationOrderAMD](VkPipelineRasterizationStateRasterizationOrderAMD.md), or [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`
*  `polygonMode` must be a valid [VkPolygonMode](VkPolygonMode.md) value
*  If `cullMode` is not `0`, `cullMode` must be a valid combination of `VkCullModeFlagBits` values
*  `frontFace` must be a valid [VkFrontFace](VkFrontFace.md) value

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, tlink:VkCullModeFlags, [VkFrontFace](VkFrontFace.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), tlink:VkPipelineRasterizationStateCreateFlags, [VkPolygonMode](VkPolygonMode.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineRasterizationStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFrontFace](VkFrontFace.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkPipelineRasterizationConservativeStateCreateInfoEXT](VkPipelineRasterizationConservativeStateCreateInfoEXT.md), [VkPipelineRasterizationLineStateCreateInfo](VkPipelineRasterizationLineStateCreateInfo.md), [VkPipelineRasterizationProvokingVertexStateCreateInfoEXT](VkPipelineRasterizationProvokingVertexStateCreateInfoEXT.md), [VkPipelineRasterizationStateRasterizationOrderAMD](VkPipelineRasterizationStateRasterizationOrderAMD.md), [VkPipelineRasterizationStateStreamCreateInfoEXT](VkPipelineRasterizationStateStreamCreateInfoEXT.md), [VkPolygonMode](VkPolygonMode.md), [VkStructureType](VkStructureType.md).
