---
title: "vkGetBufferCollectionPropertiesFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetBufferCollectionPropertiesFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetBufferCollectionPropertiesFUCHSIA - Retrieve properties from a buffer collection

## C Specification

After constraints have been set on the buffer collection by calling
[vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md) or
`vkSetBufferCollectionBufferConstraintsFUCHSIA`, call
`vkGetBufferCollectionPropertiesFUCHSIA` to retrieve the negotiated and
finalized properties of the buffer collection.

The call to `vkGetBufferCollectionPropertiesFUCHSIA` is synchronous.
It waits for the Sysmem format negotiation and buffer collection allocation
to complete before returning.

```c
VkResult vkGetBufferCollectionPropertiesFUCHSIA(
    VkDevice                                    device,
    VkBufferCollectionFUCHSIA                   collection,
    VkBufferCollectionPropertiesFUCHSIA*        pProperties);
```

## Parameters

  * `device` is the logical device handle
  * `collection` is the `VkBufferCollectionFUCHSIA` handle
  * `pProperties` is a pointer to the retrieved
    [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md) struct

## Description

For image-based buffer collections, upon calling
`vkGetBufferCollectionPropertiesFUCHSIA`, Sysmem will choose an element
of the [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md)::`pFormatConstraints`
established by the preceding call to
[vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md).
The index of the element chosen is stored in and can be retrieved from
[VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md)::`createInfoIndex`.

For buffer-based buffer collections, a single [VkBufferCreateInfo](VkBufferCreateInfo.md) is
specified as [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md)::`createInfo`.
[VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md)::`createInfoIndex` will
therefore always be zero.

`vkGetBufferCollectionPropertiesFUCHSIA` may fail if Sysmem is unable
to resolve the constraints of all of the participants in the buffer
collection.
If that occurs, `vkGetBufferCollectionPropertiesFUCHSIA` will return
`VK_ERROR_INITIALIZATION_FAILED`.

### Valid Usage
  * 
    Prior to calling `vkGetBufferCollectionPropertiesFUCHSIA`, the
    constraints on the buffer collection must have been set by either
    [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md) or
    `vkSetBufferCollectionBufferConstraintsFUCHSIA`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `collection` must be a valid `VkBufferCollectionFUCHSIA` handle
*  `pProperties` must be a valid pointer to a [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md) structure
*  `collection` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_FUCHSIA_buffer_collection, `VkBufferCollectionFUCHSIA`, [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetBufferCollectionPropertiesFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md), [VkResult](VkResult.md), [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md).
