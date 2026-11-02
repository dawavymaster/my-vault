---
title: "VkCommandPoolCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandPoolCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandPoolCreateInfo - Structure specifying parameters of a newly created command pool

## C Specification

The `VkCommandPoolCreateInfo` structure is defined as:

```c
typedef struct VkCommandPoolCreateInfo {
    VkStructureType             sType;
    const void*                 pNext;
    VkCommandPoolCreateFlags    flags;
    uint32_t                    queueFamilyIndex;
} VkCommandPoolCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkCommandPoolCreateFlagBits](VkCommandPoolCreateFlagBits.md) indicating
    usage behavior for the pool and command buffers allocated from it.
  * `queueFamilyIndex` designates a queue family as described in section
    [Queue Family Properties](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-queueprops).
    All command buffers allocated from this command pool must be submitted
    on queues from the same queue family.

## Description

### Valid Usage
  * 
    If the [`protectedMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-protectedMemory) feature is
    not enabled, the `VK_COMMAND_POOL_CREATE_PROTECTED_BIT` bit of
    `flags` must not be set
  * 
    If the `pNext` chain includes a
    `VkDataGraphProcessingEngineCreateInfoARM` structure, then
    `queueFamilyIndex` must designate a queue family that supports
    `VK_QUEUE_DATA_GRAPH_BIT_ARM`
  * 
    If the `pNext` chain includes a
    `VkDataGraphProcessingEngineCreateInfoARM` structure, each member of
    `pProcessingEngines` must be identical to
    `VkQueueFamilyDataGraphPropertiesARM`::`engine` retrieved from
    [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md) with
    `queueFamilyIndex` and the `physicalDevice` that was used to
    create `device`
  * 
    If `queueFamilyIndex` designates a queue family that supports
    `VK_QUEUE_DATA_GRAPH_BIT_ARM` and enumerates a foreign engine
    through [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md) with
    type
    `VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_NEURAL_QCOM`
    or
    `VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_COMPUTE_QCOM`,
    the `pNext` chain must include
    `VkDataGraphProcessingEngineCreateInfoARM` with
    `VkPhysicalDeviceDataGraphProcessingEngineARM`::`isForeign` set
    to `VK_TRUE` for all elements of `pProcessingEngines`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_POOL_CREATE_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkDataGraphProcessingEngineCreateInfoARM`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkCommandPoolCreateFlagBits](VkCommandPoolCreateFlagBits.md) values

## See Also

reflink:VK_VERSION_1_0, tlink:VkCommandPoolCreateFlags, [VkStructureType](VkStructureType.md), `vkCreateCommandPool`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandPoolCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandPoolCreateFlagBits](VkCommandPoolCreateFlagBits.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md).
