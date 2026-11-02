---
title: "vkCreateBufferCollectionFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkCreateBufferCollectionFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateBufferCollectionFUCHSIA - Create a new buffer collection

## C Specification

To create a `VkBufferCollectionFUCHSIA` for Vulkan to participate in the
buffer collection:

```c
VkResult vkCreateBufferCollectionFUCHSIA(
    VkDevice                                    device,
    const VkBufferCollectionCreateInfoFUCHSIA*  pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkBufferCollectionFUCHSIA*                  pCollection);
```

## Parameters

  * `device` is the logical device that creates the
    `VkBufferCollectionFUCHSIA`
  * `pCreateInfo` is a pointer to a
    `VkBufferCollectionCreateInfoFUCHSIA` structure containing
    parameters affecting creation of the buffer collection
  * `pAllocator` is a pointer to a [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
    controlling host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter
  * `pCollection` is a pointer to a `VkBufferCollectionFUCHSIA`
    handle in which the resulting buffer collection object is returned

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid `VkBufferCollectionCreateInfoFUCHSIA` structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pCollection` must be a valid pointer to a `VkBufferCollectionFUCHSIA` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_INVALID_EXTERNAL_HANDLE`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

### Host Access
All functions referencing a `VkBufferCollectionFUCHSIA` must be
externally synchronized with the exception of
`vkCreateBufferCollectionFUCHSIA`.

## See Also

reflink:VK_FUCHSIA_buffer_collection, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkBufferCollectionCreateInfoFUCHSIA`, `VkBufferCollectionFUCHSIA`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateBufferCollectionFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md).
