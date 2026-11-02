---
title: "vkGetDeviceImageSparseMemoryRequirements"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# vkGetDeviceImageSparseMemoryRequirements

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetDeviceImageSparseMemoryRequirements - Query the memory requirements for a sparse image

## C Specification

To determine the sparse memory requirements for an image resource without
creating an object, call:

```c
void vkGetDeviceImageSparseMemoryRequirements(
    VkDevice                                    device,
    const VkDeviceImageMemoryRequirements*      pInfo,
    uint32_t*                                   pSparseMemoryRequirementCount,
    VkSparseImageMemoryRequirements2*           pSparseMemoryRequirements);
```

```c
void vkGetDeviceImageSparseMemoryRequirementsKHR(
    VkDevice                                    device,
    const VkDeviceImageMemoryRequirements*      pInfo,
    uint32_t*                                   pSparseMemoryRequirementCount,
    VkSparseImageMemoryRequirements2*           pSparseMemoryRequirements);
```

## Parameters

  * `device` is the logical device intended to own the image.
  * `pInfo` is a pointer to a [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md)
    structure containing parameters required for the memory requirements
    query.
  * `pSparseMemoryRequirementCount` is a pointer to an integer related
    to the number of sparse memory requirements available or queried, as
    described below.
  * `pSparseMemoryRequirements` is either `NULL` or a pointer to an
    array of `VkSparseImageMemoryRequirements2` structures.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md) structure
*  `pSparseMemoryRequirementCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pSparseMemoryRequirementCount` is not `0`, and `pSparseMemoryRequirements` is not `NULL`, `pSparseMemoryRequirements` must be a valid pointer to an array of `pSparseMemoryRequirementCount` `VkSparseImageMemoryRequirements2` structures

## See Also

reflink:VK_KHR_maintenance4, reflink:VK_VERSION_1_3, `VkDevice`, [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md), `VkSparseImageMemoryRequirements2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeviceImageSparseMemoryRequirements).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md).
