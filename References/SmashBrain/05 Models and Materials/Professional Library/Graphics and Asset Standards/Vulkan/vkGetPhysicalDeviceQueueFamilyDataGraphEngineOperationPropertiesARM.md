---
title: "vkGetPhysicalDeviceQueueFamilyDataGraphEngineOperationPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceQueueFamilyDataGraphEngineOperationPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceQueueFamilyDataGraphEngineOperationPropertiesARM - Query the properties of a data graph processing engine and operation set combination for a specific queue family of a physical device

## C Specification

To query the properties of a data graph processing engine and operation set
combination for a specific queue family of a physical device, call:

```c
VkResult vkGetPhysicalDeviceQueueFamilyDataGraphEngineOperationPropertiesARM(
    VkPhysicalDevice                            physicalDevice,
    uint32_t                                    queueFamilyIndex,
    const VkQueueFamilyDataGraphPropertiesARM*  pQueueFamilyDataGraphProperties,
    VkBaseOutStructure*                         pProperties);
```

## Parameters

  * `physicalDevice` is the physical device to query.
  * `queueFamilyIndex` is the index of the queue family being queried.
  * `pQueueFamilyDataGraphProperties` is a pointer to a
    `VkQueueFamilyDataGraphPropertiesARM` structure that selects the
    processing engine and operation set for which the properties are
    queried.
  * `pProperties` is a pointer to a structure in which the properties
    are returned.

## Description

### Valid property queries for specific engines and operations
```text
| Engine | Operation Type | Operation Name | Operation Version | Property structure
| Any | Any | `TOSA.XXXXXX.X` where `X` is a digit between 0 and 9 | Any | [VkQueueFamilyDataGraphTOSAPropertiesARM](VkQueueFamilyDataGraphTOSAPropertiesARM.md)
| Any | Any | `OpticalFlow` | Any | [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md)
```

### Valid Usage
  * 
    The `VkQueueFamilyDataGraphPropertiesARM` structure pointed to by
    `pQueueFamilyDataGraphProperties` must have been obtained by a
    prior call to [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md)
    with the same `physicalDevice` and `queueFamilyIndex`
  * 
    `pProperties` must be a valid structure of the appropriate type as
    defined in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-valid-engine-operation-queries](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-valid-engine-operation-queries)

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pQueueFamilyDataGraphProperties` must be a valid pointer to a valid `VkQueueFamilyDataGraphPropertiesARM` structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ARM_data_graph_instruction_set_tosa, reflink:VK_ARM_data_graph_optical_flow, `VkBaseOutStructure`, [VkPhysicalDevice](VkPhysicalDevice.md), `VkQueueFamilyDataGraphPropertiesARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceQueueFamilyDataGraphEngineOperationPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkQueueFamilyDataGraphOpticalFlowPropertiesARM](VkQueueFamilyDataGraphOpticalFlowPropertiesARM.md), [VkQueueFamilyDataGraphTOSAPropertiesARM](VkQueueFamilyDataGraphTOSAPropertiesARM.md), [VkResult](VkResult.md), [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md).
