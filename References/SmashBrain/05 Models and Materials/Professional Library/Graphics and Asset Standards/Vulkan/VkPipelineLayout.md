---
title: "VkPipelineLayout"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkPipelineLayout

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineLayout - Opaque handle to a pipeline layout object

## C Specification

Access to descriptor sets from a pipeline is accomplished through a
_pipeline layout_.
Zero or more descriptor set layouts and zero or more push constant ranges
are combined to form a pipeline layout object describing the complete set of
resources that can be accessed by a pipeline.
The pipeline layout represents a sequence of descriptor sets with each
having a specific layout.
This sequence of layouts is used to determine the interface between shader
stages and shader resources.
Each pipeline is created using a pipeline layout.

Pipeline layout objects are represented by `VkPipelineLayout` handles:

```c
VK_DEFINE_NON_DISPATCHABLE_HANDLE(VkPipelineLayout)

```

## See Also

dlink:VK_DEFINE_NON_DISPATCHABLE_HANDLE, reflink:VK_VERSION_1_0, [VkBindDescriptorBufferEmbeddedSamplersInfoEXT](VkBindDescriptorBufferEmbeddedSamplersInfoEXT.md), [VkBindDescriptorSetsInfo](VkBindDescriptorSetsInfo.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md), [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md), [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), [VkPushConstantsInfo](VkPushConstantsInfo.md), [VkPushDescriptorSetInfo](VkPushDescriptorSetInfo.md), [VkPushDescriptorSetWithTemplateInfo](VkPushDescriptorSetWithTemplateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkSetDescriptorBufferOffsetsInfoEXT](VkSetDescriptorBufferOffsetsInfoEXT.md), [vkCmdBindDescriptorBufferEmbeddedSamplersEXT](vkCmdBindDescriptorBufferEmbeddedSamplersEXT.md), [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md), [vkCmdPushConstants](vkCmdPushConstants.md), [vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md), [vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md), [vkCmdPushDescriptorSetWithTemplate](vkCmdPushDescriptorSetWithTemplate.md), [vkCmdPushDescriptorSetWithTemplate](vkCmdPushDescriptorSetWithTemplate.md), [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md), [vkCreatePipelineLayout](vkCreatePipelineLayout.md), `vkDestroyPipelineLayout`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineLayout).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindDescriptorBufferEmbeddedSamplersInfoEXT](VkBindDescriptorBufferEmbeddedSamplersInfoEXT.md), [VkBindDescriptorSetsInfo](VkBindDescriptorSetsInfo.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkDescriptorUpdateTemplateCreateInfo](VkDescriptorUpdateTemplateCreateInfo.md), [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md), [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), [VkPushConstantsInfo](VkPushConstantsInfo.md), [VkPushDescriptorSetInfo](VkPushDescriptorSetInfo.md), [VkPushDescriptorSetWithTemplateInfo](VkPushDescriptorSetWithTemplateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkSetDescriptorBufferOffsetsInfoEXT](VkSetDescriptorBufferOffsetsInfoEXT.md), [vkCmdBindDescriptorBufferEmbeddedSamplersEXT](vkCmdBindDescriptorBufferEmbeddedSamplersEXT.md), [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md), [vkCmdPushConstants](vkCmdPushConstants.md), [vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md), [vkCmdPushDescriptorSetWithTemplate](vkCmdPushDescriptorSetWithTemplate.md), [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md), [vkCreatePipelineLayout](vkCreatePipelineLayout.md).
