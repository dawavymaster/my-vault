---
title: "VkMemoryMarkerInfoAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkMemoryMarkerInfoAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryMarkerInfoAMD - Memory marker write info

## C Specification

`VkMemoryMarkerInfoAMD` is defined as:

```c
typedef struct VkMemoryMarkerInfoAMD {
    VkStructureType             sType;
    const void*                 pNext;
    VkPipelineStageFlags2KHR    stage;
    VkDeviceAddressRangeKHR     dstRange;
    VkAddressCommandFlagsKHR    dstFlags;
    uint32_t                    marker;
} VkMemoryMarkerInfoAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stage` specifies the pipeline stage whose completion triggers the
    marker write.
  * `dstRange` is the `VkDeviceAddressRangeKHR` where the marker
    will be written.
  * `dstFlags` is a tlink:VkAddressCommandFlagsKHR value defining the
    copy flags for the destination address range.
  * `marker` is the 32-bit value of the marker.

## Description

### Valid Usage

  * 
    If the range specified by `dstRange` is not bound completely
    to memory when accessed, `dstFlags` must not include
    `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`
  * 
    If the buffer from which the range specified by `dstRange` was
    queried was created with `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `dstFlags` must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If the buffer from which the range specified by `dstRange` was
    queried was created without `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `dstFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    `dstFlags` must not include both
    `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created with
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `dstFlags` must
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created without
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `dstFlags` must not
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    `dstFlags` must not include both
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `dstFlags` must include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created without
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `dstFlags` must not include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`

  * 
    If the `geometryShader` feature is not
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `stage` must not contain
    `VK_PIPELINE_STAGE_2_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `stage` must not contain
    `VK_PIPELINE_STAGE_2_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    nor the `attachmentFragmentShadingRate` features are enabled,
    `stage` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `subpassShading` feature is not
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_SUBPASS_SHADER_BIT_HUAWEI`
  * 
    If the `invocationMask` feature is not
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_INVOCATION_MASK_BIT_HUAWEI`
  * 
    If neither the `VK_NV_ray_tracing` extension nor the
    `rayTracingPipeline` feature are
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
  * 
    If the `rayTracingMaintenance1`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`
  * 
    If the
    [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
  * 
    `stage` must include only a single pipeline stage
  * 
    The buffer from which `dstRange` was queried must have been created
    with `VK_BUFFER_USAGE_TRANSFER_DST_BIT` usage flag
  * 
    `dstRange`.address must be a multiple of 4
  * 
    `dstRange`.size must be greater than or equal to 4

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_MARKER_INFO_AMD`
*  `pNext` must be `NULL`
*  `stage` must be a valid combination of `VkPipelineStageFlagBits2KHR` values
*  If `dstFlags` is not `0`, `dstFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values

## See Also

reflink:VK_AMD_buffer_marker, reflink:VK_KHR_device_address_commands, tlink:VkAddressCommandFlagsKHR, `VkDeviceAddressRangeKHR`, tlink:VkPipelineStageFlags2, [VkStructureType](VkStructureType.md), [vkCmdWriteMarkerToMemoryAMD](vkCmdWriteMarkerToMemoryAMD.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryMarkerInfoAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkStructureType](VkStructureType.md), [vkCmdWriteMarkerToMemoryAMD](vkCmdWriteMarkerToMemoryAMD.md).
