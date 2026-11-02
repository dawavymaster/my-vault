---
title: "VkCommandBufferInheritanceInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferInheritanceInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandBufferInheritanceInfo - Structure specifying command buffer inheritance information

## C Specification

If the command buffer is a secondary command buffer, then the
`VkCommandBufferInheritanceInfo` structure defines any state that will
be inherited from the primary command buffer:

```c
typedef struct VkCommandBufferInheritanceInfo {
    VkStructureType                  sType;
    const void*                      pNext;
    VkRenderPass                     renderPass;
    uint32_t                         subpass;
    VkFramebuffer                    framebuffer;
    VkBool32                         occlusionQueryEnable;
    VkQueryControlFlags              queryFlags;
    VkQueryPipelineStatisticFlags    pipelineStatistics;
} VkCommandBufferInheritanceInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `renderPass` is a `VkRenderPass` object defining which render
    passes the [VkCommandBuffer](VkCommandBuffer.md) will be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-compatibility) with and can be executed within.
  * `subpass` is the index of the subpass within the render pass
    instance that the [VkCommandBuffer](VkCommandBuffer.md) will be executed within.
  * `framebuffer` can refer to the `VkFramebuffer` object that the
    [VkCommandBuffer](VkCommandBuffer.md) will be rendering to if it is executed within a
    render pass instance.
    It can be dlink:VK_NULL_HANDLE if the framebuffer is not known.
**NOTE**
Specifying the exact framebuffer that the secondary command buffer will be
executed with may result in better performance at command buffer execution
time.
  * `occlusionQueryEnable` specifies whether the command buffer can be
    executed while an occlusion query is active in the primary command
    buffer.
    If this is `VK_TRUE`, then this command buffer can be executed
    whether the primary command buffer has an occlusion query active or not.
    If this is `VK_FALSE`, then the primary command buffer must not
    have an occlusion query active.
  * `queryFlags` specifies the query flags that can be used by an
    active occlusion query in the primary command buffer when this secondary
    command buffer is executed.
    If this value includes the `VK_QUERY_CONTROL_PRECISE_BIT` bit, then
    the active query can return boolean results or actual sample counts.
    If this bit is not set, then the active query must not use the
    `VK_QUERY_CONTROL_PRECISE_BIT` bit.
  * `pipelineStatistics` is a bitmask of
    [VkQueryPipelineStatisticFlagBits](VkQueryPipelineStatisticFlagBits.md) specifying the set of pipeline
    statistics that can be counted by an active query in the primary
    command buffer when this secondary command buffer is executed.
    If this value includes a given bit, then this command buffer can be
    executed whether the primary command buffer has a pipeline statistics
    query active that includes this bit or not.
    If this value excludes a given bit, then the active pipeline statistics
    query must not be from a query pool that counts that statistic.

## Description

If the [VkCommandBuffer](VkCommandBuffer.md) will not be executed within a render pass
instance,
or if the render pass instance was begun with [vkCmdBeginRendering](vkCmdBeginRendering.md),
`renderPass`, `subpass`, and `framebuffer` are ignored.

### Valid Usage
  * 
    If the [`inheritedQueries`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inheritedQueries) feature is
    not enabled, `occlusionQueryEnable` must be `VK_FALSE`
  * 
    If the [`inheritedQueries`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inheritedQueries) feature is
    enabled, `queryFlags` must be a valid combination of
    `VkQueryControlFlagBits` values
  * 
    If the [`inheritedQueries`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inheritedQueries) feature is
    not enabled, `queryFlags` must be `0`
  * 
    If the [`pipelineStatisticsQuery`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineStatisticsQuery) feature is enabled,
    `pipelineStatistics` must be a valid combination of
    [VkQueryPipelineStatisticFlagBits](VkQueryPipelineStatisticFlagBits.md) values
  * 
    If the [`pipelineStatisticsQuery`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineStatisticsQuery) feature is not enabled,
    `pipelineStatistics` must be `0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCommandBufferInheritanceConditionalRenderingInfoEXT](VkCommandBufferInheritanceConditionalRenderingInfoEXT.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md), [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md), or [VkTileMemoryBindInfoQCOM](VkTileMemoryBindInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  Both of `framebuffer`, and `renderPass` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), `VkFramebuffer`, tlink:VkQueryControlFlags, tlink:VkQueryPipelineStatisticFlags, `VkRenderPass`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferInheritanceInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentSampleCountInfoAMD](VkAttachmentSampleCountInfoAMD.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), [VkCommandBufferInheritanceConditionalRenderingInfoEXT](VkCommandBufferInheritanceConditionalRenderingInfoEXT.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md), [VkCommandBufferInheritanceRenderingInfo](VkCommandBufferInheritanceRenderingInfo.md), [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), [VkCustomResolveCreateInfoEXT](VkCustomResolveCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkMultiviewPerViewAttributesInfoNVX](VkMultiviewPerViewAttributesInfoNVX.md), [VkQueryPipelineStatisticFlagBits](VkQueryPipelineStatisticFlagBits.md), [VkRenderPassTileShadingCreateInfoQCOM](VkRenderPassTileShadingCreateInfoQCOM.md), [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md), [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md), [VkStructureType](VkStructureType.md), [VkTileMemoryBindInfoQCOM](VkTileMemoryBindInfoQCOM.md), [vkCmdBeginRendering](vkCmdBeginRendering.md).
