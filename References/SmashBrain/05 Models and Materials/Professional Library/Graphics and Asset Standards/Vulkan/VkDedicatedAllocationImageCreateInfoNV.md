---
title: "VkDedicatedAllocationImageCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkDedicatedAllocationImageCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDedicatedAllocationImageCreateInfoNV - Specify that an image is bound to a dedicated memory resource

## C Specification

If the `pNext` chain includes a
`VkDedicatedAllocationImageCreateInfoNV` structure, then that structure
includes an enable controlling whether the image will have a dedicated
memory allocation bound to it.

The `VkDedicatedAllocationImageCreateInfoNV` structure is defined as:

```c
typedef struct VkDedicatedAllocationImageCreateInfoNV {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           dedicatedAllocation;
} VkDedicatedAllocationImageCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `dedicatedAllocation` specifies whether the image will have a
    dedicated allocation bound to it.

## Description

**NOTE**
Using a dedicated allocation for color and depth/stencil attachments or
other large images may improve performance on some devices.

### Valid Usage
  * 
    If `dedicatedAllocation` is `VK_TRUE`,
    [VkImageCreateInfo](VkImageCreateInfo.md)::`flags` must not include
    `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`,
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`, or
    `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEDICATED_ALLOCATION_IMAGE_CREATE_INFO_NV`

### Structure Chaining
Extends the structure::
  * [VkImageCreateInfo](VkImageCreateInfo.md)

## See Also

reflink:VK_NV_dedicated_allocation, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDedicatedAllocationImageCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md).
