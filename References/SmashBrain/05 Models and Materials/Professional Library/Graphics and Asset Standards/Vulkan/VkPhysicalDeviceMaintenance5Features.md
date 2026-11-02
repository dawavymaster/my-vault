---
title: "VkPhysicalDeviceMaintenance5Features"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMaintenance5Features

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceMaintenance5Features - Structure describing whether the implementation supports maintenance5 functionality

## C Specification

The `VkPhysicalDeviceMaintenance5Features` structure is defined as:

```c
typedef struct VkPhysicalDeviceMaintenance5Features {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           maintenance5;
} VkPhysicalDeviceMaintenance5Features;
```

```c
typedef VkPhysicalDeviceMaintenance5Features VkPhysicalDeviceMaintenance5FeaturesKHR;

```

## Members

This structure describes the following feature:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * [[{anchor-prefix}features-maintenance5]] `maintenance5` indicates
    that the implementation supports the following:
    * The ability to expose support for the optional format
     `VK_FORMAT_A1B5G5R5_UNORM_PACK16`.
    * The ability to expose support for the optional format
     `VK_FORMAT_A8_UNORM`.
    * A property to indicate that multisample coverage operations are
     performed after sample counting in EarlyFragmentTests mode.
    * Creating a `VkBufferView` with a subset of the associated
     `VkBuffer` usage using [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md).
    * A new function [vkCmdBindIndexBuffer2](vkCmdBindIndexBuffer2.md), allowing a range of memory
     to be bound as an index buffer.
    * [vkGetDeviceProcAddr](vkGetDeviceProcAddr.md) will return `NULL` for function pointers of
     core functions for versions higher than the version requested by the
     application.
    * [vkCmdBindVertexBuffers2](vkCmdBindVertexBuffers2.md) supports using `VK_WHOLE_SIZE` in the
     `pSizes` parameter.
    * If `PointSize` is not written, a default value of `1.0` is used for
     the size of points.
    * [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) can be added as a chained structure to
     pipeline creation via [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), rather
     than having to create a shader module.
    * A function [vkGetRenderingAreaGranularity](vkGetRenderingAreaGranularity.md) to query the optimal
     render area for a dynamic rendering instance.
    * A property to indicate that depth/stencil texturing operations with
     `VK_COMPONENT_SWIZZLE_ONE` have defined behavior.
    * [vkGetDeviceImageSubresourceLayout](vkGetDeviceImageSubresourceLayout.md) allows an application to
     perform a [vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md) query without having to
     create an image.
    * `VK_REMAINING_ARRAY_LAYERS` as the `layerCount` member of
     `VkImageSubresourceLayers`.
    * A property to indicate whether `PointSize` controls the final
     rasterization of polygons if [polygon mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-polygonmode) is
     `VK_POLYGON_MODE_POINT`.
    * Two properties to indicate the non-strict line rasterization algorithm
     used.
    * Two new flags words [VkPipelineCreateFlagBits2](VkPipelineCreateFlagBits2.md) and
     [VkBufferUsageFlagBits2](VkBufferUsageFlagBits2.md).
    * Physical-device-level functions can now be called with any value in
     the valid range for a type beyond the defined enumerants, such that
     applications can avoid checking individual features, extensions, or
     versions before querying supported properties of a particular
     enumerant.
    * Copies between images of any type are allowed, with 1D images treated
     as 2D images with a height of `1`.

If the `VkPhysicalDeviceMaintenance5Features` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceMaintenance5Features`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_5_FEATURES`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMaintenance5Features).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferUsageFlagBits2](VkBufferUsageFlagBits2.md), [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkPipelineCreateFlagBits2](VkPipelineCreateFlagBits2.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCmdBindIndexBuffer2](vkCmdBindIndexBuffer2.md), [vkCmdBindVertexBuffers2](vkCmdBindVertexBuffers2.md), [vkGetDeviceImageSubresourceLayout](vkGetDeviceImageSubresourceLayout.md), [vkGetDeviceProcAddr](vkGetDeviceProcAddr.md), [vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), [vkGetRenderingAreaGranularity](vkGetRenderingAreaGranularity.md).
