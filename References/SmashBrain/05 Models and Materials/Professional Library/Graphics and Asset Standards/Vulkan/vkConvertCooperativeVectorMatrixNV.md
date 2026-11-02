---
title: "vkConvertCooperativeVectorMatrixNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkConvertCooperativeVectorMatrixNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkConvertCooperativeVectorMatrixNV - Convert a cooperative vector matrix from one layout and type to another

## C Specification

To query the size of a cooperative vector matrix, or to convert a matrix to
another layout and type, call:

```c
VkResult vkConvertCooperativeVectorMatrixNV(
    VkDevice                                    device,
    const VkConvertCooperativeVectorMatrixInfoNV* pInfo);
```

## Parameters

  * `device` is the device.
  * `pInfo` is a pointer to a
    [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md) structure containing
    information about the layout conversion.

## Description

If `pInfo`->dstData is `NULL`, then the number of bytes required to
store the converted matrix is returned in `pDstSize`.
Otherwise, `pInfo`->pDstSize must point to a variable set by the user
to the number of bytes in `pInfo`->dstData, and on return the variable
is overwritten with the number of bytes actually written to
`pInfo`->dstData.
`pInfo`->srcData can be `NULL` when `pInfo`->dstData is `NULL`.
If `pInfo`->pDstSize is less than the number of bytes required to store
the converted matrix, no bytes will be written, and `VK_INCOMPLETE` will
be returned instead of `VK_SUCCESS`, to indicate that not enough space
was provided.

### Valid Usage
  * 
    If `pInfo`->srcData.hostAddress is `NULL`, then
    `pInfo`->dstData.hostAddress must be `NULL`
  * 
    If `pInfo`->srcData.hostAddress is not `NULL`, then
    `pInfo`->srcSize must be large enough to contain the source matrix,
    based either on the standard matrix layout or based on the size filled
    out by this command
  * 
    If `pInfo`->dstData.hostAddress is not `NULL`, then the value
    pointed to by `pInfo`->pDstSize must be large enough to contain the
    destination matrix, based either on the standard matrix layout or based
    on the size filled out by this command
  * 
    If `pInfo`->dstData.hostAddress is not `NULL`, the source and
    destination memory ranges must not overlap

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md) structure

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_cooperative_vector, [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkConvertCooperativeVectorMatrixNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md), [VkResult](VkResult.md).
