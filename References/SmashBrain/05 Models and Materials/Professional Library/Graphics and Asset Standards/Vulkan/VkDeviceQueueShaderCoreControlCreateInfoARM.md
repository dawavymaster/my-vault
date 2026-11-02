---
title: "VkDeviceQueueShaderCoreControlCreateInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkDeviceQueueShaderCoreControlCreateInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceQueueShaderCoreControlCreateInfoARM - Control the number of shader cores used by queues

## C Specification

The number of shader cores used by a queue can be controlled by adding a
`VkDeviceQueueShaderCoreControlCreateInfoARM` structure to the
`pNext` chain of [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md) structures.

The `VkDeviceQueueShaderCoreControlCreateInfoARM` structure is defined
as:

```c
typedef struct VkDeviceQueueShaderCoreControlCreateInfoARM {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           shaderCoreCount;
} VkDeviceQueueShaderCoreControlCreateInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `shaderCoreCount` is the number of shader cores this queue uses.

## Description

Queues created without specifying
`VkDeviceQueueShaderCoreControlCreateInfoARM` will default to using all
the shader cores available.

### Valid Usage
  * 
    `shaderCoreCount` must be greater than 0 and less than or equal to
    the total number of shader cores as reported via
    [VkPhysicalDeviceShaderCoreBuiltinsPropertiesARM](VkPhysicalDeviceShaderCoreBuiltinsPropertiesARM.md)::`shaderCoreCount`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_QUEUE_SHADER_CORE_CONTROL_CREATE_INFO_ARM`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md)

## See Also

reflink:VK_ARM_scheduling_controls, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceQueueShaderCoreControlCreateInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkDeviceQueueCreateInfo](VkDeviceQueueCreateInfo.md), [VkPhysicalDeviceShaderCoreBuiltinsPropertiesARM](VkPhysicalDeviceShaderCoreBuiltinsPropertiesARM.md), [VkStructureType](VkStructureType.md).
