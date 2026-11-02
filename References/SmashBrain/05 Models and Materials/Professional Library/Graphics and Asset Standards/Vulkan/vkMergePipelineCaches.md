---
title: "vkMergePipelineCaches"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkMergePipelineCaches

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkMergePipelineCaches - Combine the data stores of pipeline caches

## C Specification

Pipeline cache objects can be merged using the command:

```c
VkResult vkMergePipelineCaches(
    VkDevice                                    device,
    VkPipelineCache                             dstCache,
    uint32_t                                    srcCacheCount,
    const VkPipelineCache*                      pSrcCaches);
```

## Parameters

  * `device` is the logical device that owns the pipeline cache objects.
  * `dstCache` is the handle of the pipeline cache to merge results
    into.
  * `srcCacheCount` is the length of the `pSrcCaches` array.
  * `pSrcCaches` is a pointer to an array of pipeline cache handles,
    which will be merged into `dstCache`.
    The previous contents of `dstCache` are included after the merge.

## Description

**NOTE**
The details of the merge operation are implementation-dependent, but
implementations should merge the contents of the specified pipelines and
prune duplicate entries.

### Valid Usage
  * 
    `dstCache` must not appear in the list of source caches
  * 
    Host access to `dstCache` must be externally synchronized
    if it was not created with
    `VK_PIPELINE_CACHE_CREATE_INTERNALLY_SYNCHRONIZED_MERGE_BIT_KHR`
  * 
    `dstCache` must not have been created with the `headerVersion`
    member of [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md)::`pInitialData` equal to
    `VK_PIPELINE_CACHE_HEADER_VERSION_DATA_GRAPH_QCOM`
  * 
    Each member of pSrcCaches must not have been created with the
    `headerVersion` member of
    [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md)::`pInitialData` equal to
    `VK_PIPELINE_CACHE_HEADER_VERSION_DATA_GRAPH_QCOM`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `dstCache` must be a valid [VkPipelineCache](VkPipelineCache.md) handle
*  `pSrcCaches` must be a valid pointer to an array of `srcCacheCount` valid [VkPipelineCache](VkPipelineCache.md) handles
*  `srcCacheCount` must be greater than `0`
*  `dstCache` must have been created, allocated, or retrieved from `device`
*  Each element of `pSrcCaches` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, [VkPipelineCache](VkPipelineCache.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkMergePipelineCaches).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineCache](VkPipelineCache.md), [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md), [VkResult](VkResult.md).
