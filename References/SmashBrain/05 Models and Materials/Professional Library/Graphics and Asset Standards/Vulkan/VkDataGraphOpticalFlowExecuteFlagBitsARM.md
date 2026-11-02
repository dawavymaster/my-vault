---
title: "VkDataGraphOpticalFlowExecuteFlagBitsARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphOpticalFlowExecuteFlagBitsARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphOpticalFlowExecuteFlagBitsARM - Bits specifying flags for an optical flow vector calculation

## C Specification

Bits which can be set in
[VkDataGraphPipelineOpticalFlowDispatchInfoARM](VkDataGraphPipelineOpticalFlowDispatchInfoARM.md)::`flags`,
controlling optical flow execution, are:

```c
typedef enum VkDataGraphOpticalFlowExecuteFlagBitsARM {
    VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_DISABLE_TEMPORAL_HINTS_BIT_ARM = 0x00000001,
    VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_INPUT_UNCHANGED_BIT_ARM = 0x00000002,
    VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_REFERENCE_UNCHANGED_BIT_ARM = 0x00000004,
    VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_INPUT_IS_PREVIOUS_REFERENCE_BIT_ARM = 0x00000008,
    VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_REFERENCE_IS_PREVIOUS_INPUT_BIT_ARM = 0x00000010,
} VkDataGraphOpticalFlowExecuteFlagBitsARM;
```

## Description

  * `VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_DISABLE_TEMPORAL_HINTS_BIT_ARM`
    specifies that temporal hints from previously generated flow vector map
    are not used.
    If temporal hints are enabled, the optical flow vector map from previous
    `vkCmdDispatchDataGraphARM` calls in the same graph pipeline session
    may be automatically used as hints for the current
    `vkCmdDispatchDataGraphARM` call, to take advantage of temporal
    correlation in a video sequence.
    Temporal hints should be disabled if there is a-priori knowledge of no
    temporal correlation (e.g. a scene change, independent successive image
    pairs).
  * `VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_INPUT_UNCHANGED_BIT_ARM`
    specifies that the contents of the input image are the same as in the
    previously executed `vkCmdDispatchDataGraphARM` call in the same
    graph pipeline session.
  * `VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_REFERENCE_UNCHANGED_BIT_ARM`
    specifies that the contents of the reference image are the same as in
    the previously executed `vkCmdDispatchDataGraphARM` call in the same
    graph pipeline session.
  * `VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_INPUT_IS_PREVIOUS_REFERENCE_BIT_ARM`
    specifies that the contents of the input image are the same as the
    contents of the reference image in the previously executed
    `vkCmdDispatchDataGraphARM` call in the same graph pipeline session.
  * `VK_DATA_GRAPH_OPTICAL_FLOW_EXECUTE_REFERENCE_IS_PREVIOUS_INPUT_BIT_ARM`
    specifies that the contents of the reference image are the same as the
    contents of the input image in the previously executed
    `vkCmdDispatchDataGraphARM` call in the same graph pipeline session.

## See Also

reflink:VK_ARM_data_graph_optical_flow, tlink:VkDataGraphOpticalFlowExecuteFlagsARM

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphOpticalFlowExecuteFlagBitsARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineOpticalFlowDispatchInfoARM](VkDataGraphPipelineOpticalFlowDispatchInfoARM.md).
