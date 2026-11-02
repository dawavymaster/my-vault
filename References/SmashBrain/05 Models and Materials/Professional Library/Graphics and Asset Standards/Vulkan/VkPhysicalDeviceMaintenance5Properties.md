---
title: "VkPhysicalDeviceMaintenance5Properties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMaintenance5Properties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceMaintenance5Properties - Structure describing various implementation-defined properties introduced with VK_KHR_maintenance5

## C Specification

The `VkPhysicalDeviceMaintenance5Properties` structure is defined as:

```c
typedef struct VkPhysicalDeviceMaintenance5Properties {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           earlyFragmentMultisampleCoverageAfterSampleCounting;
    VkBool32           earlyFragmentSampleMaskTestBeforeSampleCounting;
    VkBool32           depthStencilSwizzleOneSupport;
    VkBool32           polygonModePointSize;
    VkBool32           nonStrictSinglePixelWideLinesUseParallelogram;
    VkBool32           nonStrictWideLinesUseParallelogram;
} VkPhysicalDeviceMaintenance5Properties;
```

```c
typedef VkPhysicalDeviceMaintenance5Properties VkPhysicalDeviceMaintenance5PropertiesKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * `earlyFragmentMultisampleCoverageAfterSampleCounting` is a boolean
    value indicating whether the [fragment shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-shader) and
    [multisample coverage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-covg) operations are performed after
    [sample counting](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-samplecount) for [fragment
    shaders](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-shader) with `EarlyFragmentTests` execution mode.
  * `earlyFragmentSampleMaskTestBeforeSampleCounting` is a boolean value
    indicating whether the [sample mask test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-samplemask) operation
    is performed before [sample counting](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-samplecount) for
    [fragment shaders](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-shader) using the `EarlyFragmentTests`
    execution mode.
  * `depthStencilSwizzleOneSupport` is a boolean indicating that
    depth/stencil texturing operations with `VK_COMPONENT_SWIZZLE_ONE`
    have defined behavior.
  * `polygonModePointSize` is a boolean value indicating whether the
    point size of the final rasterization of polygons with
    `VK_POLYGON_MODE_POINT` is controlled by `PointSize`.
  * `nonStrictSinglePixelWideLinesUseParallelogram` is a boolean value
    indicating whether non-strict lines with a width of 1.0 are rasterized
    as parallelograms or using Bresenham's algorithm.
  * `nonStrictWideLinesUseParallelogram` is a boolean value indicating
    whether non-strict lines with a width greater than 1.0 are rasterized as
    parallelograms or using Bresenham's algorithm.

If the `VkPhysicalDeviceMaintenance5Properties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MAINTENANCE_5_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMaintenance5Properties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
