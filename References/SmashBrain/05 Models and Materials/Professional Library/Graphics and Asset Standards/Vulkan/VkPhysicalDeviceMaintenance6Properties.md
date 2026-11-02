---
title: "VkPhysicalDeviceMaintenance6Properties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMaintenance6Properties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceMaintenance6Properties - Structure describing various implementation-defined properties introduced with VK_KHR_maintenance6

## C Specification

The `VkPhysicalDeviceMaintenance6Properties` structure is defined as:

```c
typedef struct VkPhysicalDeviceMaintenance6Properties {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           blockTexelViewCompatibleMultipleLayers;
    uint32_t           maxCombinedImageSamplerDescriptorCount;
    VkBool32           fragmentShadingRateClampCombinerInputs;
} VkPhysicalDeviceMaintenance6Properties;
```

```c
typedef VkPhysicalDeviceMaintenance6Properties VkPhysicalDeviceMaintenance6PropertiesKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * `blockTexelViewCompatibleMultipleLayers` is a boolean value
    indicating that an implementation supports creating image views with
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT` where the
    `layerCount` member of `subresourceRange` is greater than `1`.
  * `maxCombinedImageSamplerDescriptorCount` is the maximum number of
    descriptors that the implementation uses for sampled images with
    [{YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion).
  * `fragmentShadingRateClampCombinerInputs` is a boolean value
    indicating that an implementation clamps the inputs to
    [combiner operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-combining).

If the `VkPhysicalDeviceMaintenance6Properties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_6_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_maintenance6, reflink:VK_VERSION_1_4, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMaintenance6Properties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
