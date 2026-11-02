---
title: "VkQueueFamilyDataGraphOpticalFlowPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkQueueFamilyDataGraphOpticalFlowPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueueFamilyDataGraphOpticalFlowPropertiesARM - Structure describing optical flow properties of a processing engine and operation set for a specific queue family of a physical device

## C Specification

The `VkQueueFamilyDataGraphOpticalFlowPropertiesARM` structure is
defined as:

```c
typedef struct VkQueueFamilyDataGraphOpticalFlowPropertiesARM {
    VkStructureType                           sType;
    void*                                     pNext;
    VkDataGraphOpticalFlowGridSizeFlagsARM    supportedOutputGridSizes;
    VkDataGraphOpticalFlowGridSizeFlagsARM    supportedHintGridSizes;
    VkBool32                                  hintSupported;
    VkBool32                                  costSupported;
    uint32_t                                  minWidth;
    uint32_t                                  minHeight;
    uint32_t                                  maxWidth;
    uint32_t                                  maxHeight;
} VkQueueFamilyDataGraphOpticalFlowPropertiesARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `supportedOutputGridSizes`
    are the supported tlink:VkDataGraphOpticalFlowGridSizeFlagsARM which
    can be specified in
    [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md)::`outputGridSize`.
  *  `supportedHintGridSizes` are
    the supported tlink:VkDataGraphOpticalFlowGridSizeFlagsARM which can be
    specified in
    [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md)::`hintGridSize`.
  *  `hintSupported` is a boolean describing
    whether using hint flow vector map is supported in an optical flow graph
    pipeline.
  *  `costSupported` is a boolean describing
    whether cost map generation is supported in an optical flow graph
    pipeline.
  *  `minWidth` is the minimum width in pixels for
    images used in an optical flow graph pipeline.
  *  `minHeight` is the minimum height in pixels
    for images used in an optical flow graph pipeline.
  *  `maxWidth` is the maximum width in pixels for
    images used in an optical flow graph pipeline.
  *  `maxHeight` is the maximum height in pixels
    for images used in an optical flow graph pipeline.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_QUEUE_FAMILY_DATA_GRAPH_OPTICAL_FLOW_PROPERTIES_ARM`
*  `pNext` must be `NULL`

## See Also

reflink:VK_ARM_data_graph_optical_flow, `VkBool32`, tlink:VkDataGraphOpticalFlowGridSizeFlagsARM, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueueFamilyDataGraphOpticalFlowPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md), [VkStructureType](VkStructureType.md).
