---
title: "vkGetPipelineIndirectMemoryRequirementsNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# vkGetPipelineIndirectMemoryRequirementsNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPipelineIndirectMemoryRequirementsNV - Get the memory requirements for the compute indirect pipeline

## C Specification

To determine the memory requirements for a compute pipeline's metadata,
call:

```c
void vkGetPipelineIndirectMemoryRequirementsNV(
    VkDevice                                    device,
    const VkComputePipelineCreateInfo*          pCreateInfo,
    VkMemoryRequirements2*                      pMemoryRequirements);
```

## Parameters

  * `device` is the logical device that owns the buffer.
  * `pCreateInfo` is a [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md) structure
    specifying the creation parameters of the compute pipeline whose memory
    requirements are being queried.
  * `pMemoryRequirements` is a pointer to a `VkMemoryRequirements2`
    structure in which the requested pipeline's memory requirements are
    returned.

## Description

If `pCreateInfo`->pNext chain includes a pointer to a
[VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md) structure, then the contents of
that structure are ignored.

### Valid Usage
  * 
    The [[VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedComputePipelines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedComputePipelines)
    feature must be enabled
  * 
    `pCreateInfo`->flags must include
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md) structure
*  `pMemoryRequirements` must be a valid pointer to a `VkMemoryRequirements2` structure

## See Also

reflink:VK_NV_device_generated_commands_compute, [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), `VkDevice`, `VkMemoryRequirements2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPipelineIndirectMemoryRequirementsNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md).
