---
title: "VkComputePipelineIndirectBufferInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkComputePipelineIndirectBufferInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkComputePipelineIndirectBufferInfoNV - Structure describing the device address where pipeline's metadata will be saved

## C Specification

The `VkComputePipelineIndirectBufferInfoNV` structure is defined as:

```c
typedef struct VkComputePipelineIndirectBufferInfoNV {
    VkStructureType    sType;
    const void*        pNext;
    VkDeviceAddress    deviceAddress;
    VkDeviceSize       size;
    VkDeviceAddress    pipelineDeviceAddressCaptureReplay;
} VkComputePipelineIndirectBufferInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `deviceAddress` is the address where the pipeline's metadata will be
    stored.
  * `size` is the size of pipeline's metadata that was queried using
    [vkGetPipelineIndirectMemoryRequirementsNV](vkGetPipelineIndirectMemoryRequirementsNV.md).
  * `pipelineDeviceAddressCaptureReplay` is the device address where
    pipeline's metadata was originally saved and can now be used to
    re-populate `deviceAddress` for replay.

## Description

If `pipelineDeviceAddressCaptureReplay` is zero, no specific address is
requested.
If `pipelineDeviceAddressCaptureReplay` is not zero, then it must be an
address retrieved from an identically created pipeline on the same
implementation.
The pipeline metadata must also be placed on an identically created buffer
and at the same offset using the [vkCmdUpdatePipelineIndirectBufferNV](vkCmdUpdatePipelineIndirectBufferNV.md)
command.

### Valid Usage
  * 
    The [[VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedComputePipelines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedComputePipelines)
    feature must be enabled
  * 
    The pipeline creation flags in
    [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)::`flags` must include
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`
  * 
    `deviceAddress` must be aligned to the
    `VkMemoryRequirements2`::`memoryRequirements`.alignment, as
    returned by [vkGetPipelineIndirectMemoryRequirementsNV](vkGetPipelineIndirectMemoryRequirementsNV.md)
  * 
    `deviceAddress` must have been allocated from a buffer that was
    created with both the `VK_BUFFER_USAGE_TRANSFER_DST_BIT` and
    `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage flags set
  * 
    `size` must be greater than or equal to the
    `VkMemoryRequirements2`::`memoryRequirements`.size, as returned
    by [vkGetPipelineIndirectMemoryRequirementsNV](vkGetPipelineIndirectMemoryRequirementsNV.md)
  * 
    If `pipelineDeviceAddressCaptureReplay` is non-zero then the
    [[VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedComputeCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedComputeCaptureReplay)
    feature must be enabled
  * 
    If `pipelineDeviceAddressCaptureReplay` is non-zero then that
    address must have been allocated with flag
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` set
  * 
    If `pipelineDeviceAddressCaptureReplay` is non-zero, the
    `pipeline` must have been recreated for replay
  * 
    `pipelineDeviceAddressCaptureReplay` must satisfy the
    `alignment` and `size` requirements similar to
    `deviceAddress`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMPUTE_PIPELINE_INDIRECT_BUFFER_INFO_NV`
*  `deviceAddress` must be a valid `VkDeviceAddress` value
*  If `pipelineDeviceAddressCaptureReplay` is not `0`, `pipelineDeviceAddressCaptureReplay` must be a valid `VkDeviceAddress` value

### Structure Chaining
Extends the structure::
  * [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)

## See Also

reflink:VK_NV_device_generated_commands_compute, `VkDeviceAddress`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkComputePipelineIndirectBufferInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md), [VkStructureType](VkStructureType.md), [vkCmdUpdatePipelineIndirectBufferNV](vkCmdUpdatePipelineIndirectBufferNV.md), [vkGetPipelineIndirectMemoryRequirementsNV](vkGetPipelineIndirectMemoryRequirementsNV.md).
