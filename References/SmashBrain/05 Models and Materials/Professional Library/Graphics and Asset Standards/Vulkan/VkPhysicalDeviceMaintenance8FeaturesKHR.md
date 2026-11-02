---
title: "VkPhysicalDeviceMaintenance8FeaturesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMaintenance8FeaturesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceMaintenance8FeaturesKHR - Structure describing whether the implementation supports maintenance8 functionality

## C Specification

The `VkPhysicalDeviceMaintenance8FeaturesKHR` structure is defined as:

```c
typedef struct VkPhysicalDeviceMaintenance8FeaturesKHR {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           maintenance8;
} VkPhysicalDeviceMaintenance8FeaturesKHR;
```

## Members

This structure describes the following feature:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `maintenance8` indicates that the
    implementation supports the following:
    * Allow copies between depth/stencil and "`matching`" color attachments
    * Allow `dstCache` in [vkMergePipelineCaches](vkMergePipelineCaches.md) to be implicitly
     synchronized.
    * Require src/dst sync scopes to work when doing queue family ownership
     transfers
    * Support `Offset` (as an alternative to `ConstOffset`) image
     operand in texture sampling and fetch operations
    * Use the SPIR-V definition of `OpSRem` and `OpSMod`, making these
     operations produce well-defined results for negative operands
    * Loosen layer restrictions when blitting from 3D images to other image
     types
    * Add space for an additional 64 access flags for use with
     [VkMemoryBarrier2](VkMemoryBarrier2.md), [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md), and
     [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md)

## Description

If the `VkPhysicalDeviceMaintenance8FeaturesKHR` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceMaintenance8FeaturesKHR`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_8_FEATURES_KHR`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_KHR_maintenance8, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMaintenance8FeaturesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkMemoryBarrier2](VkMemoryBarrier2.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), [vkMergePipelineCaches](vkMergePipelineCaches.md).
