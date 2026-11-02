---
title: "VkPipelineColorBlendStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkPipelineColorBlendStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineColorBlendStateCreateInfo - Structure specifying parameters of a newly created pipeline color blend state

## C Specification

The `VkPipelineColorBlendStateCreateInfo` structure is defined as:

```c
typedef struct VkPipelineColorBlendStateCreateInfo {
    VkStructureType                               sType;
    const void*                                   pNext;
    VkPipelineColorBlendStateCreateFlags          flags;
    VkBool32                                      logicOpEnable;
    VkLogicOp                                     logicOp;
    uint32_t                                      attachmentCount;
    const VkPipelineColorBlendAttachmentState*    pAttachments;
    float                                         blendConstants[4];
} VkPipelineColorBlendStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of
    [VkPipelineColorBlendStateCreateFlagBits](VkPipelineColorBlendStateCreateFlagBits.md) specifying additional
    color blending information.
  * `logicOpEnable` controls whether to apply [Logical Operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-logicop).
  * `logicOp` selects which logical operation to apply.
  * `attachmentCount` is the number of
    [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md) elements in
    `pAttachments`.
    It is ignored if the pipeline is created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`, and
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT` dynamic states set, and
    either `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT` set or the
    [advancedBlendCoherentOperations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-advancedBlendCoherentOperations)
    feature is not enabled.
  * `pAttachments` is a pointer to an array of
    [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md) structures defining blend
    state for each color attachment.
    It is ignored if the pipeline is created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`, and
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT` dynamic states set, and
    either `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT` set or the
    [advancedBlendCoherentOperations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-advancedBlendCoherentOperations)
    feature is not enabled.
  * `blendConstants` is a pointer to an array of four values used as the
    R, G, B, and A components of the blend constant that are used in
    blending, depending on the [blend factor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-blendfactors).

## Description

### Valid Usage
  * 
    If the [`independentBlend`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-independentBlend) feature is
    not enabled, all elements of `pAttachments` must be identical
  * 
    If the [`logicOp`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-logicOp) feature is not enabled,
    `logicOpEnable` must be `VK_FALSE`
  * 
    If `logicOpEnable` is `VK_TRUE`, `logicOp` must be a valid
    [VkLogicOp](VkLogicOp.md) value
  * 
    If the [`rasterizationOrderColorAttachmentAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rasterizationOrderColorAttachmentAccess) feature is not enabled,
    `flags` must not include
    `VK_PIPELINE_COLOR_BLEND_STATE_CREATE_RASTERIZATION_ORDER_ATTACHMENT_ACCESS_BIT_EXT`
  * 
    If `attachmentCount` is not `0`
    , and any of `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`, or
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT` are not set,
    `pAttachments` must be a valid pointer to an array of
    `attachmentCount` valid [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)
    structures

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_COLOR_BLEND_STATE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkPipelineColorBlendAdvancedStateCreateInfoEXT](VkPipelineColorBlendAdvancedStateCreateInfoEXT.md) or [VkPipelineColorWriteCreateInfoEXT](VkPipelineColorWriteCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkPipelineColorBlendStateCreateFlagBits](VkPipelineColorBlendStateCreateFlagBits.md) values
*  If `attachmentCount` is not `0`, and `pAttachments` is not `NULL`, `pAttachments` must be a valid pointer to an array of `attachmentCount` valid [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md) structures

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkLogicOp](VkLogicOp.md), [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md), tlink:VkPipelineColorBlendStateCreateFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineColorBlendStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkLogicOp](VkLogicOp.md), [VkPipelineColorBlendAdvancedStateCreateInfoEXT](VkPipelineColorBlendAdvancedStateCreateInfoEXT.md), [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md), [VkPipelineColorBlendStateCreateFlagBits](VkPipelineColorBlendStateCreateFlagBits.md), [VkPipelineColorWriteCreateInfoEXT](VkPipelineColorWriteCreateInfoEXT.md), [VkStructureType](VkStructureType.md).
