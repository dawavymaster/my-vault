---
title: "VkPhysicalDeviceSubgroupSizeControlProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceSubgroupSizeControlProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceSubgroupSizeControlProperties - Structure describing the control subgroup size properties of an implementation

## C Specification

The `VkPhysicalDeviceSubgroupSizeControlProperties` structure is defined
as:

```c
typedef struct VkPhysicalDeviceSubgroupSizeControlProperties {
    VkStructureType       sType;
    void*                 pNext;
    uint32_t              minSubgroupSize;
    uint32_t              maxSubgroupSize;
    uint32_t              maxComputeWorkgroupSubgroups;
    VkShaderStageFlags    requiredSubgroupSizeStages;
} VkPhysicalDeviceSubgroupSizeControlProperties;
```

```c
typedef VkPhysicalDeviceSubgroupSizeControlProperties VkPhysicalDeviceSubgroupSizeControlPropertiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}limits-minSubgroupSize]] `minSubgroupSize` is the
    minimum subgroup size supported by this device.
    `minSubgroupSize` is at least one if any of the physical device's
    queues support `VK_QUEUE_GRAPHICS_BIT` or
    `VK_QUEUE_COMPUTE_BIT`.
    `minSubgroupSize` is a power-of-two.
    `minSubgroupSize` is less than or equal to `maxSubgroupSize`.
    `minSubgroupSize` is less than or equal to [`subgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subgroupSize).
  * [[{anchor-prefix}limits-maxSubgroupSize]] `maxSubgroupSize` is the
    maximum subgroup size supported by this device.
    `maxSubgroupSize` is at least one if any of the physical device's
    queues support `VK_QUEUE_GRAPHICS_BIT` or
    `VK_QUEUE_COMPUTE_BIT`.
    `maxSubgroupSize` is a power-of-two.
    `maxSubgroupSize` is greater than or equal to `minSubgroupSize`.
    `maxSubgroupSize` is greater than or equal to [`subgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subgroupSize).
  * [[{anchor-prefix}limits-maxComputeWorkgroupSubgroups]]
    `maxComputeWorkgroupSubgroups` is the maximum number of subgroups
    supported by the implementation within a workgroup.
  * [[{anchor-prefix}limits-requiredSubgroupSizeStages]]
    `requiredSubgroupSizeStages` is a bitfield of what shader stages
    support having a required subgroup size specified.

If the `VkPhysicalDeviceSubgroupSizeControlProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

If [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`supportedOperations`
includes [`VK_SUBGROUP_FEATURE_QUAD_BIT`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroup-quad),
`minSubgroupSize` must be greater than or equal to 4.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SUBGROUP_SIZE_CONTROL_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_subgroup_size_control, reflink:VK_VERSION_1_3, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceSubgroupSizeControlProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md), [VkStructureType](VkStructureType.md).
