---
title: "VkPhysicalDeviceVulkan11Properties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceVulkan11Properties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceVulkan11Properties - Structure specifying physical device properties for functionality promoted to Vulkan 1.1

## C Specification

The `VkPhysicalDeviceVulkan11Properties` structure is defined as:

```c
typedef struct VkPhysicalDeviceVulkan11Properties {
    VkStructureType            sType;
    void*                      pNext;
    uint8_t                    deviceUUID[VK_UUID_SIZE];
    uint8_t                    driverUUID[VK_UUID_SIZE];
    uint8_t                    deviceLUID[VK_LUID_SIZE];
    uint32_t                   deviceNodeMask;
    VkBool32                   deviceLUIDValid;
    uint32_t                   subgroupSize;
    VkShaderStageFlags         subgroupSupportedStages;
    VkSubgroupFeatureFlags     subgroupSupportedOperations;
    VkBool32                   subgroupQuadOperationsInAllStages;
    VkPointClippingBehavior    pointClippingBehavior;
    uint32_t                   maxMultiviewViewCount;
    uint32_t                   maxMultiviewInstanceIndex;
    VkBool32                   protectedNoFault;
    uint32_t                   maxPerSetDescriptors;
    VkDeviceSize               maxMemoryAllocationSize;
} VkPhysicalDeviceVulkan11Properties;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

  * `deviceUUID` is an array of `VK_UUID_SIZE` `uint8_t` values
    representing a universally unique identifier for the device.
  * `driverUUID` is an array of `VK_UUID_SIZE` `uint8_t` values
    representing a universally unique identifier for the driver build in use
    by the device.
  * `deviceLUID` is an array of `VK_LUID_SIZE` `uint8_t` values
    representing a locally unique identifier for the device.
  * `deviceNodeMask` is a `uint32_t` bitfield identifying the node
    within a linked device adapter corresponding to the device.
  * `deviceLUIDValid` is a boolean value that will be `VK_TRUE` if
    `deviceLUID` contains a valid LUID and `deviceNodeMask` contains
    a valid node mask, and `VK_FALSE` if they do not.

  *  `subgroupSize` is the default
    number of invocations in each subgroup.
    `subgroupSize` is at least 1 if any of the physical device's queues
    support `VK_QUEUE_GRAPHICS_BIT` or `VK_QUEUE_COMPUTE_BIT`.
    `subgroupSize` is a power-of-two.
  * 
    `subgroupSupportedStages` is a bitfield of [VkShaderStageFlagBits](VkShaderStageFlagBits.md)
    describing the shader stages that group     operations with subgroup scope are
    supported in.
    `subgroupSupportedStages` will have the `VK_SHADER_STAGE_COMPUTE_BIT`
    bit set if any of the physical device's queues support
    `VK_QUEUE_COMPUTE_BIT`.
  * 
    `subgroupSupportedOperations` is a bitmask of
    [VkSubgroupFeatureFlagBits](VkSubgroupFeatureFlagBits.md) specifying the sets of
    group operations with
    subgroup scope supported on this device.
    `subgroupSupportedOperations` will have the
    `VK_SUBGROUP_FEATURE_BASIC_BIT` bit set if any of the physical
    device's queues support `VK_QUEUE_GRAPHICS_BIT` or
    `VK_QUEUE_COMPUTE_BIT`.
  * 
    `subgroupQuadOperationsInAllStages` is a boolean specifying whether
    quad group operations are available in all
    stages, or are restricted to fragment and compute stages.
  *  `pointClippingBehavior` is a
    `VkPointClippingBehavior` value specifying the point clipping
    behavior supported by the implementation.
  * 
    `maxMultiviewViewCount` is one greater than the maximum view index
    that can be used in a subpass.
  * 
    `maxMultiviewInstanceIndex` is the maximum valid value of instance
    index allowed to be generated by a drawing command recorded within a
    subpass of a multiview render pass instance.
  *  `protectedNoFault`
    specifies how an implementation behaves when an application attempts to
    write to unprotected memory in a protected queue operation, read from
    protected memory in an unprotected queue operation, or perform a query
    in a protected queue operation.
    If this limit is `VK_TRUE`, such writes will be discarded or have
    undefined: values written; reads and queries will return poison.
    If this limit is `VK_FALSE`, applications must not perform these
    operations.
    See `memory-protected-access-rules` for more information.
  * 
    `maxPerSetDescriptors` is a maximum number of descriptors (summed
    over all descriptor types) in a single descriptor set that is guaranteed
    to satisfy any implementation-dependent constraints on the size of a
    descriptor set itself.
    Applications can query whether a descriptor set that goes beyond this
    limit is supported using [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md).
  * 
    `maxMemoryAllocationSize` is the maximum size of a memory allocation
    that can be created, even if there is more space available in the heap.
    If [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`allocationSize` is larger the error
    `VK_ERROR_OUT_OF_DEVICE_MEMORY` may be returned.

If the `VkPhysicalDeviceVulkan11Properties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

These properties correspond to Vulkan 1.1 functionality.

The members of `VkPhysicalDeviceVulkan11Properties` have the same values
as the corresponding members of [VkPhysicalDeviceIDProperties](VkPhysicalDeviceIDProperties.md),
[VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md),
`VkPhysicalDevicePointClippingProperties`,
[VkPhysicalDeviceMultiviewProperties](VkPhysicalDeviceMultiviewProperties.md),
[VkPhysicalDeviceProtectedMemoryProperties](VkPhysicalDeviceProtectedMemoryProperties.md), and
[VkPhysicalDeviceMaintenance3Properties](VkPhysicalDeviceMaintenance3Properties.md).

**NOTE**
The `subgroupSupportedStages`, `subgroupSupportedOperations`, and
`subgroupQuadOperationsInAllStages` members of this structure correspond
respectively to the
[VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`supportedStages`,
[VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`supportedOperations`, and
[VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`quadOperationsInAllStages`
members, but add the `subgroup` prefix to the member name.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_1_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_VERSION_1_2, `VkBool32`, `VkDeviceSize`, `VkPointClippingBehavior`, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), tlink:VkSubgroupFeatureFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceVulkan11Properties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkPhysicalDeviceIDProperties](VkPhysicalDeviceIDProperties.md), [VkPhysicalDeviceMaintenance3Properties](VkPhysicalDeviceMaintenance3Properties.md), [VkPhysicalDeviceMultiviewProperties](VkPhysicalDeviceMultiviewProperties.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPhysicalDeviceProtectedMemoryProperties](VkPhysicalDeviceProtectedMemoryProperties.md), [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [VkSubgroupFeatureFlagBits](VkSubgroupFeatureFlagBits.md), [vkGetDescriptorSetLayoutSupport](vkGetDescriptorSetLayoutSupport.md).
