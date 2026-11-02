---
title: "vkCreatePipelineBinariesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkCreatePipelineBinariesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreatePipelineBinariesKHR - Create pipeline binaries from a pipeline or previously retrieved data

## C Specification

To create pipeline binary objects, call:

```c
VkResult vkCreatePipelineBinariesKHR(
    VkDevice                                    device,
    const VkPipelineBinaryCreateInfoKHR*        pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkPipelineBinaryHandlesInfoKHR*             pBinaries);
```

## Parameters

  * `device` is the logical device that creates the pipeline binary
    objects.
  * `pCreateInfo` is a pointer to a [VkPipelineBinaryCreateInfoKHR](VkPipelineBinaryCreateInfoKHR.md)
    structure that contains the data to create the pipeline binaries from.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pBinaries` is a pointer to a [VkPipelineBinaryHandlesInfoKHR](VkPipelineBinaryHandlesInfoKHR.md)
    structure in which the resulting pipeline binaries are returned.

## Description

The implementation will attempt to create all pipeline binaries.
If creation fails for any pipeline binary, then:

  - The corresponding entry in the `pPipelineBinaries` output array will
    be filled with dlink:VK_NULL_HANDLE.
  - The [VkResult](VkResult.md) returned by `vkCreatePipelineBinariesKHR` will
    contain the error value for the first entry in the output array in
    `pBinaries` containing dlink:VK_NULL_HANDLE.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkPipelineBinaryCreateInfoKHR](VkPipelineBinaryCreateInfoKHR.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pBinaries` must be a valid pointer to a [VkPipelineBinaryHandlesInfoKHR](VkPipelineBinaryHandlesInfoKHR.md) structure

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_PIPELINE_BINARY_MISSING_KHR`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_pipeline_binary, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkPipelineBinaryCreateInfoKHR](VkPipelineBinaryCreateInfoKHR.md), [VkPipelineBinaryHandlesInfoKHR](VkPipelineBinaryHandlesInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreatePipelineBinariesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkPipelineBinaryCreateInfoKHR](VkPipelineBinaryCreateInfoKHR.md), [VkPipelineBinaryHandlesInfoKHR](VkPipelineBinaryHandlesInfoKHR.md), [VkResult](VkResult.md).
