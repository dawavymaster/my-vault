---
title: "vkReleaseCapturedPipelineDataKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkReleaseCapturedPipelineDataKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkReleaseCapturedPipelineDataKHR - Release captured pipeline binary data

## C Specification

To release pipeline resources captured with
`VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR`, call:

```c
VkResult vkReleaseCapturedPipelineDataKHR(
    VkDevice                                    device,
    const VkReleaseCapturedPipelineDataInfoKHR* pInfo,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the logical device that created the pipeline object.
  * `pInfo` is a pointer to a `VkReleaseCapturedPipelineDataInfoKHR`
    structure which describes the pipeline to release the data from.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

The implementation may free any resources captured as a result of creating
the pipeline with `VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR` and put
the pipeline into a state as if
`VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR` had not been provided at
pipeline creation time.

**NOTE**
Any resources captured as a result of creating the pipeline with
`VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR` are implicitly freed by
`vkDestroyPipeline`.

### Valid Usage
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `pipeline` was
    created, a compatible set of callbacks must be provided in
    `pAllocator`
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `pipeline` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid `VkReleaseCapturedPipelineDataInfoKHR` structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_pipeline_binary, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkReleaseCapturedPipelineDataInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkReleaseCapturedPipelineDataKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md).
