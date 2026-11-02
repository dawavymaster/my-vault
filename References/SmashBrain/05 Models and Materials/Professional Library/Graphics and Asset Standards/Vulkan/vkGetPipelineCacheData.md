---
title: "vkGetPipelineCacheData"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetPipelineCacheData

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPipelineCacheData - Get the data store from a pipeline cache

## C Specification

Data can be retrieved from a pipeline cache object using the command:

```c
VkResult vkGetPipelineCacheData(
    VkDevice                                    device,
    VkPipelineCache                             pipelineCache,
    size_t*                                     pDataSize,
    void*                                       pData);
```

## Parameters

  * `device` is the logical device that owns the pipeline cache.
  * `pipelineCache` is the pipeline cache to retrieve data from.
  * `pDataSize` is a pointer to a `size_t` value related to the
    amount of data in the pipeline cache, as described below.
  * `pData` is either `NULL` or a pointer to a buffer.

## Description

If `pData` is `NULL`, then the maximum size of the data that can be
retrieved from the pipeline cache, in bytes, is returned in `pDataSize`.
Otherwise, `pDataSize` must point to a variable set by the application
to the size of the buffer, in bytes, pointed to by `pData`, and on
return the variable is overwritten with the amount of data actually written
to `pData`.
If `pDataSize` is less than the maximum size that can be retrieved by
the pipeline cache, at most `pDataSize` bytes will be written to
`pData`, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all of the pipeline cache was
returned.

Any data written to `pData` is valid and can be provided as the
`pInitialData` member of the [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md) structure
passed to [vkCreatePipelineCache](vkCreatePipelineCache.md).

Two calls to `vkGetPipelineCacheData` with the same parameters must
retrieve the same data unless a command that modifies the contents of the
cache is called between them.

The initial bytes written to `pData` must be a header as described in
the [Pipeline Cache Header](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-cache-header) section.

If `pDataSize` is less than what is necessary to store this header,
nothing will be written to `pData` and zero will be written to
`pDataSize`.

**NOTE**
This query does not behave consistently with the behavior described in
[Opaque Binary Data Results](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-binaryresults), for historical
reasons.

If the amount of data available is larger than the passed `pDataSize`,
the query returns up to the size of the passed buffer, and signals overflow
with a `VK_INCOMPLETE` success status instead of returning a
`VK_ERROR_NOT_ENOUGH_SPACE_KHR` error status.

### Valid Usage
  * 
    `pipelineCache` must not have been created with the
    `headerVersion` member of
    [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md)::`pInitialData` equal to
    `VK_PIPELINE_CACHE_HEADER_VERSION_DATA_GRAPH_QCOM`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pipelineCache` must be a valid [VkPipelineCache](VkPipelineCache.md) handle
*  `pDataSize` must be a valid pointer to a `size_t` value
*  If the value referenced by `pDataSize` is not `0`, and `pData` is not `NULL`, `pData` must be a valid pointer to an array of `pDataSize` bytes
*  `pipelineCache` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, [VkPipelineCache](VkPipelineCache.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPipelineCacheData).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineCache](VkPipelineCache.md), [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md), [VkResult](VkResult.md), [vkCreatePipelineCache](vkCreatePipelineCache.md).
