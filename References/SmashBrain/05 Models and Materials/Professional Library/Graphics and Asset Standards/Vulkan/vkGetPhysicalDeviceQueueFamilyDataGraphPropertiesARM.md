---
title: "vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM - Query the data processing engines and the operations they support for a given queue family of a physical device

## C Specification

To query the data graph processing engines and operations they support for a
specific queue family of a physical device, call:

```c
VkResult vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM(
    VkPhysicalDevice                            physicalDevice,
    uint32_t                                    queueFamilyIndex,
    uint32_t*                                   pQueueFamilyDataGraphPropertyCount,
    VkQueueFamilyDataGraphPropertiesARM*        pQueueFamilyDataGraphProperties);
```

## Parameters

  * `physicalDevice` is the physical device to query.
  * `queueFamilyIndex` is the index of the queue family being queried.
  * `pQueueFamilyDataGraphPropertyCount` is a pointer to an integer
    related to the number of properties available or queried.
  * `pQueueFamilyDataGraphProperties` is either `NULL` or a pointer to
    an array of `VkQueueFamilyDataGraphPropertiesARM` structures.

## Description

If `pQueueFamilyDataGraphProperties` is `NULL`, then the number of
properties available is returned in
`pQueueFamilyDataGraphPropertyCount`.
Otherwise, `pQueueFamilyDataGraphPropertyCount` must point to a
variable set by the application to the number of elements in the
`pQueueFamilyDataGraphProperties` array, and on return the variable is
overwritten with the number of structures actually written to
`pQueueFamilyDataGraphProperties`.
If `pQueueFamilyDataGraphPropertyCount` is less than the number of
properties available, at most `pQueueFamilyDataGraphPropertyCount`
structures will be written, and `VK_INCOMPLETE` will be returned instead
of `VK_SUCCESS`, to indicate that not all the available properties were
returned.

If the [dataGraphModel](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraphModelQCOM) feature is supported,
the implementation must return at least one property with engine type
`VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_NEURAL_QCOM` or
`VK_PHYSICAL_DEVICE_DATA_GRAPH_PROCESSING_ENGINE_TYPE_COMPUTE_QCOM`.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pQueueFamilyDataGraphPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pQueueFamilyDataGraphPropertyCount` is not `0`, and `pQueueFamilyDataGraphProperties` is not `NULL`, `pQueueFamilyDataGraphProperties` must be a valid pointer to an array of `pQueueFamilyDataGraphPropertyCount` `VkQueueFamilyDataGraphPropertiesARM` structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ARM_data_graph, [VkPhysicalDevice](VkPhysicalDevice.md), `VkQueueFamilyDataGraphPropertiesARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).
