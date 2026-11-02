---
title: "vkGetGeneratedCommandsMemoryRequirementsNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# vkGetGeneratedCommandsMemoryRequirementsNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetGeneratedCommandsMemoryRequirementsNV - Retrieve the buffer allocation requirements for generated commands

## C Specification

With ``VK_NV_device_generated_commands``, to retrieve the memory size
and alignment requirements of a particular execution state call:

```c
void vkGetGeneratedCommandsMemoryRequirementsNV(
    VkDevice                                    device,
    const VkGeneratedCommandsMemoryRequirementsInfoNV* pInfo,
    VkMemoryRequirements2*                      pMemoryRequirements);
```

## Parameters

  * `device` is the logical device that owns the buffer.
  * `pInfo` is a pointer to a
    [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md) structure containing
    parameters required for the memory requirements query.
  * `pMemoryRequirements` is a pointer to a `VkMemoryRequirements2`
    structure in which the memory requirements of the buffer object are
    returned.

## Description

### Valid Usage
  * 
    The [`VkPhysicalDeviceDeviceGeneratedCommandsFeaturesNV`::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommandsNV)
    feature must be enabled
  * 
    If `pInfo`->pipelineBindPoint is of type
    `VK_PIPELINE_BIND_POINT_COMPUTE`, then the
    [[VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedCompute`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCompute)
    feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md) structure
*  `pMemoryRequirements` must be a valid pointer to a `VkMemoryRequirements2` structure

## See Also

reflink:VK_NV_device_generated_commands, `VkDevice`, [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md), `VkMemoryRequirements2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetGeneratedCommandsMemoryRequirementsNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md).
