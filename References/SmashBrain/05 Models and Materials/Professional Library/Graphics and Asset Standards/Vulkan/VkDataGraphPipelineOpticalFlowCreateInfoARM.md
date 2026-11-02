---
title: "VkDataGraphPipelineOpticalFlowCreateInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineOpticalFlowCreateInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineOpticalFlowCreateInfoARM - Structure specifying the parameters of a newly-created optical flow graph pipeline

## C Specification

The `VkDataGraphPipelineOpticalFlowCreateInfoARM` structure is defined
as:

```c
typedef struct VkDataGraphPipelineOpticalFlowCreateInfoARM {
    VkStructureType                              sType;
    void*                                        pNext;
    uint32_t                                     width;
    uint32_t                                     height;
    VkFormat                                     imageFormat;
    VkFormat                                     flowVectorFormat;
    VkFormat                                     costFormat;
    VkDataGraphOpticalFlowGridSizeFlagsARM       outputGridSize;
    VkDataGraphOpticalFlowGridSizeFlagsARM       hintGridSize;
    VkDataGraphOpticalFlowPerformanceLevelARM    performanceLevel;
    VkDataGraphOpticalFlowCreateFlagsARM         flags;
} VkDataGraphPipelineOpticalFlowCreateInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `width` is the width in pixels of the input or reference image to be
    bound to this optical flow pipeline.
  * `height` is the height in pixels of the input or reference image to
    be bound to this optical flow pipeline.
  * `imageFormat` is the [VkFormat](VkFormat.md) of the input and reference image
    to be bound to this optical flow pipeline.
  * `flowVectorFormat` is the [VkFormat](VkFormat.md) of the flow vector maps
    (output or hint) to be bound to this optical flow pipeline.
  * `costFormat` is the [VkFormat](VkFormat.md) of the cost maps to be bound to
    this optical flow pipeline.
  * `outputGridSize` is exactly one bit of
    tlink:VkDataGraphOpticalFlowGridSizeFlagsARM specifying the grid size of
    the output flow and cost maps to be bound to this optical flow pipeline.
    The size of the output flow and cost maps is a function of the input
    image dimensions and `outputGridSize` and is calculated as follows: +
    $OutputWidth = {lceil} `width` / OutputGridWidth {rceil}$ +
    $OutputHeight = {lceil} `height` / OutputGridHeight {rceil}$ +
    where OutputGridWidth and OutputGridHeight are determined by
    `outputGridSize`.
  * `hintGridSize` is exactly one bit of
    tlink:VkDataGraphOpticalFlowGridSizeFlagsARM specifying the grid size of
    the hint flow vector map to be bound to this optical flow pipeline.
    The size of the hint maps is a function of the input image dimensions
    and `hintGridSize` and is calculated as follows: +
    $HintWidth = {lceil} `width` / HintGridWidth {rceil}$ +
    $HintHeight = {lceil} `height` / HintGridHeight {rceil}$ +
    where HintGridWidth and HintGridHeight are determined by
    `hintGridSize`.
  * `performanceLevel` is the
    `VkDataGraphOpticalFlowPerformanceLevelARM` used for this optical
    flow pipeline.
  * `flags` are the tlink:VkDataGraphOpticalFlowCreateFlagsARM used for
    this optical flow pipeline.

## Description

### Valid Usage
  * 
    `width` must be greater than or equal to
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`minWidth` and
    less than or equal to
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`maxWidth`
  * 
    `height` must be greater than or equal to
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`minHeight`
    and less than or equal to
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`maxHeight`
  * 
    `imageFormat` must be one of the formats returned by
    [vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM](vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM.md)
    for `VK_DATA_GRAPH_OPTICAL_FLOW_IMAGE_USAGE_INPUT_BIT_ARM`
  * 
    `flowVectorFormat` must be one of the formats returned by
    [vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM](vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM.md)
    for `VK_DATA_GRAPH_OPTICAL_FLOW_IMAGE_USAGE_OUTPUT_BIT_ARM`
  * 
    `costFormat` must be one of the formats returned by
    [vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM](vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM.md)
    for `VK_DATA_GRAPH_OPTICAL_FLOW_IMAGE_USAGE_COST_BIT_ARM` if
    `VK_DATA_GRAPH_OPTICAL_FLOW_CREATE_ENABLE_COST_BIT_ARM` is set in
    `flags`
  * 
    `outputGridSize` must be exactly one of the bits reported in
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`supportedOutputGridSizes`
  * 
    `hintGridSize` must be 0 or exactly one of the bits reported in
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`supportedHintGridSizes`
    if `VK_DATA_GRAPH_OPTICAL_FLOW_CREATE_ENABLE_HINT_BIT_ARM` is set in
    `flags`
  * 
    `hintGridSize` must be the same as `outputGridSize` if
    `hintGridSize` is not 0
  * 
    `VK_DATA_GRAPH_OPTICAL_FLOW_CREATE_ENABLE_HINT_BIT_ARM` must not be
    set in `flags` if
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`hintSupported`
    is `VK_FALSE`
  * 
    `VK_DATA_GRAPH_OPTICAL_FLOW_CREATE_ENABLE_COST_BIT_ARM` must not be
    set in `flags` if
    [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)::`costSupported`
    is `VK_FALSE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_OPTICAL_FLOW_CREATE_INFO_ARM`
*  `imageFormat` must be a valid [VkFormat](VkFormat.md) value
*  `flowVectorFormat` must be a valid [VkFormat](VkFormat.md) value
*  If `costFormat` is not `0`, `costFormat` must be a valid [VkFormat](VkFormat.md) value
*  If `performanceLevel` is not `0`, `performanceLevel` must be a valid `VkDataGraphOpticalFlowPerformanceLevelARM` value
*  If `flags` is not `0`, `flags` must be a valid combination of `VkDataGraphOpticalFlowCreateFlagBitsARM` values

### Structure Chaining
Extends the structure::
  * [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md)

## See Also

reflink:VK_ARM_data_graph_optical_flow, tlink:VkDataGraphOpticalFlowCreateFlagsARM, tlink:VkDataGraphOpticalFlowGridSizeFlagsARM, `VkDataGraphOpticalFlowPerformanceLevelARM`, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineOpticalFlowCreateInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkFormat](VkFormat.md), [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM](vkGetPhysicalDeviceQueueFamilyDataGraphOpticalFlowImageFormatsARM.md).
