---
title: "vkGetCudaModuleCacheNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkGetCudaModuleCacheNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetCudaModuleCacheNV - Get CUDA module cache

## C Specification

To get the CUDA module cache call:

```c
VkResult vkGetCudaModuleCacheNV(
    VkDevice                                    device,
    VkCudaModuleNV                              module,
    size_t*                                     pCacheSize,
    void*                                       pCacheData);
```

## Parameters

  * `device` is the logical device that destroys the Function.
  * `module` is the CUDA module.
  * `pCacheSize` is a pointer containing the amount of bytes to be
    copied in `pCacheData`.
  * `pCacheData` is a pointer to a buffer in which to copy the binary
    cache.

## Description

If `pCacheData` is `NULL`, then the size of the binary cache, in bytes,
is returned in `pCacheSize`.
Otherwise, `pCacheSize` must point to a variable set by the application
to the size of the buffer, in bytes, pointed to by `pCacheData`, and on
return the variable is overwritten with the amount of data actually written
to `pCacheData`.
If `pCacheSize` is less than the size of the binary shader code, nothing
is written to `pCacheData`, and `VK_INCOMPLETE` will be returned
instead of `VK_SUCCESS`.

The returned cache may then be used later for further initialization of the
CUDA module, by sending this cache _instead_ of the PTX code when using
[vkCreateCudaModuleNV](vkCreateCudaModuleNV.md).

**NOTE**
Using the binary cache instead of the original PTX code should
significantly speed up initialization of the CUDA module, given that the
whole compilation and validation will not be necessary.

As with [VkPipelineCache](VkPipelineCache.md), the binary cache depends on the specific
implementation.
The application must assume the cache upload might fail in many
circumstances and thus may have to get ready for falling back to the
original PTX code if necessary.
Most often, the cache may succeed if the same device driver and
architecture is used between the cache generation from PTX and the use of
this cache.
In the event of a new driver version or if using a different device
architecture, this cache may become invalid.

**NOTE**
This query does not behave consistently with the behavior described in
[Opaque Binary Data Results](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-binaryresults), for historical
reasons.

If the amount of data available is larger than the passed `pCacheSize`,
the query returns a `VK_INCOMPLETE` success status instead of a
`VK_ERROR_NOT_ENOUGH_SPACE_KHR` error status.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `module` must be a valid `VkCudaModuleNV` handle
*  `pCacheSize` must be a valid pointer to a `size_t` value
*  If the value referenced by `pCacheSize` is not `0`, and `pCacheData` is not `NULL`, `pCacheData` must be a valid pointer to an array of `pCacheSize` bytes
*  `module` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_cuda_kernel_launch, `VkCudaModuleNV`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetCudaModuleCacheNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineCache](VkPipelineCache.md), [VkResult](VkResult.md), [vkCreateCudaModuleNV](vkCreateCudaModuleNV.md).
