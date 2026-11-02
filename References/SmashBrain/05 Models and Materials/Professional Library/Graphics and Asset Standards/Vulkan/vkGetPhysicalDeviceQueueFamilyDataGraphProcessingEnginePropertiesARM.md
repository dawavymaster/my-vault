---
title: "vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM - Query the properties of a data graph processing engine for a specific queue family of a physical device

## C Specification

To query the properties of a data graph processing engine for a specific
queue family of a physical device, call:

```c
void vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceQueueFamilyDataGraphProcessingEngineInfoARM* pQueueFamilyDataGraphProcessingEngineInfo,
    VkQueueFamilyDataGraphProcessingEnginePropertiesARM* pQueueFamilyDataGraphProcessingEngineProperties);
```

## Parameters

  * `physicalDevice` is the physical device to query.
  * `pQueueFamilyDataGraphProcessingEngineInfo` is a pointer to a
    `VkPhysicalDeviceQueueFamilyDataGraphProcessingEngineInfoARM`
    structure that specifies the data graph processing engine and queue
    family to query.
  * `pQueueFamilyDataGraphProcessingEngineProperties` is a pointer to a
    `VkQueueFamilyDataGraphProcessingEnginePropertiesARM` structure in
    which the queried properties are returned.

## Description

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pQueueFamilyDataGraphProcessingEngineInfo` must be a valid pointer to a valid `VkPhysicalDeviceQueueFamilyDataGraphProcessingEngineInfoARM` structure
*  `pQueueFamilyDataGraphProcessingEngineProperties` must be a valid pointer to a `VkQueueFamilyDataGraphProcessingEnginePropertiesARM` structure

## See Also

reflink:VK_ARM_data_graph, [VkPhysicalDevice](VkPhysicalDevice.md), `VkPhysicalDeviceQueueFamilyDataGraphProcessingEngineInfoARM`, `VkQueueFamilyDataGraphProcessingEnginePropertiesARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md).
