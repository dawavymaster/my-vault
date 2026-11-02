---
title: "vkSetBufferCollectionImageConstraintsFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkSetBufferCollectionImageConstraintsFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkSetBufferCollectionImageConstraintsFUCHSIA - Set image-based constraints for a buffer collection

## C Specification

Setting the constraints on the buffer collection initiates the format
negotiation and allocation of the buffer collection.
To set the constraints on a `VkImage` buffer collection, call:

```c
VkResult vkSetBufferCollectionImageConstraintsFUCHSIA(
    VkDevice                                    device,
    VkBufferCollectionFUCHSIA                   collection,
    const VkImageConstraintsInfoFUCHSIA*        pImageConstraintsInfo);
```

## Parameters

  * `device` is the logical device
  * `collection` is the `VkBufferCollectionFUCHSIA` handle
  * `pImageConstraintsInfo` is a pointer to a
    [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md) structure

## Description

`vkSetBufferCollectionImageConstraintsFUCHSIA` may fail if
`pImageConstraintsInfo`->formatConstraintsCount is larger than the
implementation-defined limit.
If that occurs, `vkSetBufferCollectionImageConstraintsFUCHSIA` will
return `VK_ERROR_INITIALIZATION_FAILED`.

`vkSetBufferCollectionImageConstraintsFUCHSIA` may fail if the
implementation does not support any of the formats described by the
`pImageConstraintsInfo` structure.
If that occurs, `vkSetBufferCollectionImageConstraintsFUCHSIA` will
return `VK_ERROR_FORMAT_NOT_SUPPORTED`.

### Valid Usage
  * 
    `vkSetBufferCollectionImageConstraintsFUCHSIA` or
    `vkSetBufferCollectionBufferConstraintsFUCHSIA` must not have
    already been called on `collection`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `collection` must be a valid `VkBufferCollectionFUCHSIA` handle
*  `pImageConstraintsInfo` must be a valid pointer to a valid [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md) structure
*  `collection` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_FORMAT_NOT_SUPPORTED`
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_FUCHSIA_buffer_collection, `VkBufferCollectionFUCHSIA`, `VkDevice`, [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkSetBufferCollectionImageConstraintsFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md), [VkResult](VkResult.md).
