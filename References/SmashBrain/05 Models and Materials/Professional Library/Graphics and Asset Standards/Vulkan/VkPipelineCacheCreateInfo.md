---
title: "VkPipelineCacheCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCacheCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineCacheCreateInfo - Structure specifying parameters of a newly created pipeline cache

## C Specification

The `VkPipelineCacheCreateInfo` structure is defined as:

```c
typedef struct VkPipelineCacheCreateInfo {
    VkStructureType               sType;
    const void*                   pNext;
    VkPipelineCacheCreateFlags    flags;
    size_t                        initialDataSize;
    const void*                   pInitialData;
} VkPipelineCacheCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkPipelineCacheCreateFlagBits`
    specifying the behavior of the pipeline cache.
  * `initialDataSize` is the number of bytes in `pInitialData`.
    If `initialDataSize` is zero, the pipeline cache will initially be
    empty.
  * `pInitialData` is a pointer to previously retrieved pipeline cache
    data.
    If the pipeline cache data is incompatible (as defined below) with the
    device, the pipeline cache will be initially empty.
    If `initialDataSize` is zero, `pInitialData` is ignored.

### Valid Usage
  * 
    If `initialDataSize` is not `0`, it must be equal to the size of
    `pInitialData`, as returned by [vkGetPipelineCacheData](vkGetPipelineCacheData.md) when
    `pInitialData` was originally retrieved
  * 
    If `initialDataSize` is not `0`, `pInitialData` must have been
    retrieved from a previous call to [vkGetPipelineCacheData](vkGetPipelineCacheData.md)
  * 
    If the [`pipelineCreationCacheControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineCreationCacheControl) feature is not enabled, `flags`
    must not include
    `VK_PIPELINE_CACHE_CREATE_EXTERNALLY_SYNCHRONIZED_BIT`
  * 
    If the [`maintenance8`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance8) feature is not
    enabled, `flags` must not include
    `VK_PIPELINE_CACHE_CREATE_INTERNALLY_SYNCHRONIZED_MERGE_BIT_KHR`
  * 
    If `flags` includes
    `VK_PIPELINE_CACHE_CREATE_EXTERNALLY_SYNCHRONIZED_BIT`, it must not
    include
    `VK_PIPELINE_CACHE_CREATE_INTERNALLY_SYNCHRONIZED_MERGE_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_CACHE_CREATE_INFO`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkPipelineCacheCreateFlagBits` values
*  If `initialDataSize` is not `0`, `pInitialData` must be a valid pointer to an array of `initialDataSize` bytes

## See Also

reflink:VK_VERSION_1_0, tlink:VkPipelineCacheCreateFlags, [VkStructureType](VkStructureType.md), [vkCreatePipelineCache](vkCreatePipelineCache.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCacheCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkCreatePipelineCache](vkCreatePipelineCache.md), [vkGetPipelineCacheData](vkGetPipelineCacheData.md).
