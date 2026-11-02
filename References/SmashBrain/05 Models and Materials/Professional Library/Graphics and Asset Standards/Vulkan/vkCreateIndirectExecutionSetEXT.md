---
title: "vkCreateIndirectExecutionSetEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# vkCreateIndirectExecutionSetEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateIndirectExecutionSetEXT - Create an indirect execution set

## C Specification

Indirect Execution Sets are created by calling:

```c
VkResult vkCreateIndirectExecutionSetEXT(
    VkDevice                                    device,
    const VkIndirectExecutionSetCreateInfoEXT*  pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkIndirectExecutionSetEXT*                  pIndirectExecutionSet);
```

## Parameters

  * `device` is the logical device that creates the indirect execution
    set.
  * `pCreateInfo` is a pointer to a
    `VkIndirectExecutionSetCreateInfoEXT` structure containing
    parameters affecting creation of the indirect execution set.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pIndirectExecutionSet` is a pointer to a
    `VkIndirectExecutionSetEXT` handle in which the resulting indirect
    execution set is returned.

## Description

### Valid Usage
  * 
    The [[VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md)::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommands)
    feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid `VkIndirectExecutionSetCreateInfoEXT` structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pIndirectExecutionSet` must be a valid pointer to a `VkIndirectExecutionSetEXT` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_device_generated_commands, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkIndirectExecutionSetCreateInfoEXT`, `VkIndirectExecutionSetEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateIndirectExecutionSetEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT](VkPhysicalDeviceDeviceGeneratedCommandsFeaturesEXT.md), [VkResult](VkResult.md).
