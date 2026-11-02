---
title: "VkDirectDriverLoadingListLUNARG"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkDirectDriverLoadingListLUNARG

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDirectDriverLoadingListLUNARG - Structure specifying additional drivers to load

## C Specification

The `VkDirectDriverLoadingListLUNARG` structure is defined as:

```c
typedef struct VkDirectDriverLoadingListLUNARG {
    VkStructureType                           sType;
    const void*                               pNext;
    VkDirectDriverLoadingModeLUNARG           mode;
    uint32_t                                  driverCount;
    const VkDirectDriverLoadingInfoLUNARG*    pDrivers;
} VkDirectDriverLoadingListLUNARG;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `mode` controls the mode in which to load the provided drivers.
  * `driverCount` is the number of driver manifest paths.
  * `pDrivers` is a pointer to an array of `driverCount`
    `VkDirectDriverLoadingInfoLUNARG` structures.

## Description

When creating a Vulkan instance for which additional drivers are to be
included, add a `VkDirectDriverLoadingListLUNARG` structure to the
`pNext` chain of the [VkInstanceCreateInfo](VkInstanceCreateInfo.md) structure, and include
in it the list of `VkDirectDriverLoadingInfoLUNARG` structures which
contain the information necessary to load additional drivers.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DIRECT_DRIVER_LOADING_LIST_LUNARG`
*  `mode` must be a valid `VkDirectDriverLoadingModeLUNARG` value
*  `pDrivers` must be a valid pointer to an array of `driverCount` valid `VkDirectDriverLoadingInfoLUNARG` structures
*  `driverCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkInstanceCreateInfo](VkInstanceCreateInfo.md)

## See Also

reflink:VK_LUNARG_direct_driver_loading, `VkDirectDriverLoadingInfoLUNARG`, `VkDirectDriverLoadingModeLUNARG`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDirectDriverLoadingListLUNARG).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkStructureType](VkStructureType.md).
