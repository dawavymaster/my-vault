---
title: "VkPipelineDepthStencilStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineDepthStencilStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineDepthStencilStateCreateInfo - Structure specifying parameters of a newly created pipeline depth stencil state

## C Specification

The `VkPipelineDepthStencilStateCreateInfo` structure is defined as:

```c
typedef struct VkPipelineDepthStencilStateCreateInfo {
    VkStructureType                           sType;
    const void*                               pNext;
    VkPipelineDepthStencilStateCreateFlags    flags;
    VkBool32                                  depthTestEnable;
    VkBool32                                  depthWriteEnable;
    VkCompareOp                               depthCompareOp;
    VkBool32                                  depthBoundsTestEnable;
    VkBool32                                  stencilTestEnable;
    VkStencilOpState                          front;
    VkStencilOpState                          back;
    float                                     minDepthBounds;
    float                                     maxDepthBounds;
} VkPipelineDepthStencilStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of
    [VkPipelineDepthStencilStateCreateFlagBits](VkPipelineDepthStencilStateCreateFlagBits.md) specifying additional
    depth/stencil state information.
  * `depthTestEnable` controls whether [depth testing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth)
    is enabled.
  * `depthWriteEnable` controls whether [depth
    writes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth-write) are enabled when `depthTestEnable` is `VK_TRUE`.
    Depth writes are always disabled when `depthTestEnable` is
    `VK_FALSE`.
  * `depthCompareOp` is a [VkCompareOp](VkCompareOp.md) value specifying the
    comparison operator to use in the [Depth
    Comparison](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth-comparison) step of the [depth test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth).
  * `depthBoundsTestEnable` controls whether [depth bounds
    testing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-dbt) is enabled.
  * `stencilTestEnable` controls whether [stencil
    testing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-stencil) is enabled.
  * `front` and `back` are [VkStencilOpState](VkStencilOpState.md) values controlling
    the corresponding parameters of the [stencil test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-stencil).
  * `minDepthBounds` is the minimum depth bound used in the
    [depth bounds test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-dbt).
  * `maxDepthBounds` is the maximum depth bound used in the
    [depth bounds test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-dbt).

## Description

### Valid Usage
  * 
    If the [`depthBounds`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-depthBounds) feature is not
    enabled, `depthBoundsTestEnable` must be `VK_FALSE`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`separateStencilMaskRef`
    is `VK_FALSE`, and the value of
    `VkPipelineDepthStencilStateCreateInfo`::`stencilTestEnable` is
    `VK_TRUE`, and the value of
    [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)::`cullMode` is
    `VK_CULL_MODE_NONE`, the value of `reference` in each of the
    [VkStencilOpState](VkStencilOpState.md) structs in `front` and `back` must be
    the same
  * 
    If the [`rasterizationOrderDepthAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rasterizationOrderDepthAttachmentAccess) feature is not enabled,
    `flags` must not include
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_DEPTH_ACCESS_BIT_EXT`
  * 
    If the [`rasterizationOrderStencilAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rasterizationOrderStencilAttachmentAccess) feature is not
    enabled, `flags` must not include
    `VK_PIPELINE_DEPTH_STENCIL_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_STENCIL_ACCESS_BIT_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_DEPTH_STENCIL_STATE_CREATE_INFO`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkPipelineDepthStencilStateCreateFlagBits](VkPipelineDepthStencilStateCreateFlagBits.md) values
*  `depthCompareOp` must be a valid [VkCompareOp](VkCompareOp.md) value
*  `front` must be a valid [VkStencilOpState](VkStencilOpState.md) structure
*  `back` must be a valid [VkStencilOpState](VkStencilOpState.md) structure

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, [VkCompareOp](VkCompareOp.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), tlink:VkPipelineDepthStencilStateCreateFlags, [VkStencilOpState](VkStencilOpState.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineDepthStencilStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCompareOp](VkCompareOp.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkPipelineDepthStencilStateCreateFlagBits](VkPipelineDepthStencilStateCreateFlagBits.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [VkStencilOpState](VkStencilOpState.md), [VkStructureType](VkStructureType.md).
