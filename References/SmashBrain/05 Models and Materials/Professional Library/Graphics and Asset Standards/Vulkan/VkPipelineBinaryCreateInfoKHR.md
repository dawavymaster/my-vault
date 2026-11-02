---
title: "VkPipelineBinaryCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineBinaryCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineBinaryCreateInfoKHR - Structure specifying where to retrieve data for pipeline binary creation

## C Specification

The `VkPipelineBinaryCreateInfoKHR` structure is defined as:

```c
typedef struct VkPipelineBinaryCreateInfoKHR {
    VkStructureType                          sType;
    const void*                              pNext;
    const VkPipelineBinaryKeysAndDataKHR*    pKeysAndDataInfo;
    VkPipeline                               pipeline;
    const VkPipelineCreateInfoKHR*           pPipelineCreateInfo;
} VkPipelineBinaryCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pKeysAndDataInfo` is `NULL` or a pointer to a
    `VkPipelineBinaryKeysAndDataKHR` structure that contains keys and
    data to create the pipeline binaries from.
  * `pipeline` is dlink:VK_NULL_HANDLE or a `VkPipeline` that
    contains data to create the pipeline binaries from.
  * `pPipelineCreateInfo` is `NULL` or a pointer to a
    `VkPipelineCreateInfoKHR` structure with the pipeline creation info.
    This is used to probe the implementation's internal cache for pipeline
    binaries.

## Description

When `pPipelineCreateInfo` is not `NULL`, an implementation will attempt
to retrieve pipeline binary data from an internal cache external to the
application if
[`pipelineBinaryInternalCache`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-pipelineBinaryInternalCache) is
`VK_TRUE`.
Applications can use this to determine if a pipeline can be created
without compilation.
If the implementation fails to create a pipeline binary due to missing an
internal cache entry, `VK_PIPELINE_BINARY_MISSING_KHR` is returned.
If creation succeeds, the resulting binary can be used to create a
pipeline.
`VK_PIPELINE_BINARY_MISSING_KHR` may be returned for any reason in this
situation, even if creating a pipeline binary with the same parameters that
succeeded earlier.

If
[`pipelineBinaryPrecompiledInternalCache`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-pipelineBinaryPrecompiledInternalCache)
is `VK_TRUE`, the implementation may be able to create pipeline
binaries even when `pPipelineCreateInfo` has not been used to create
binaries before by the application.

**NOTE**
On some platforms, internal pipeline caches may be pre-populated before
running the application.

### Valid Usage
  * 
    If `pipeline` is not dlink:VK_NULL_HANDLE, `pipeline` must have
    been created with `VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR`
  * 
    If `pipeline` is not dlink:VK_NULL_HANDLE,
    [vkReleaseCapturedPipelineDataKHR](vkReleaseCapturedPipelineDataKHR.md) must not have been called on
    `pipeline` prior to this command
  * 
    If
    [`pipelineBinaryInternalCache`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-pipelineBinaryInternalCache)
    is `VK_FALSE` pPipelineCreateInfo must be `NULL`
  * 
    If `device` was created with
    `VkDevicePipelineBinaryInternalCacheControlKHR`::`disableInternalCache`
    set to `VK_TRUE`, `pPipelineCreateInfo` must be `NULL`
  * 
    One and only one of `pKeysAndDataInfo`, `pipeline`, or
    `pPipelineCreateInfo` must be non-`NULL`
  * 
    If `pPipelineCreateInfo` is not `NULL`, the `pNext` chain of
    `pPipelineCreateInfo` must not set
    [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` to a value greater than
    `0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_BINARY_CREATE_INFO_KHR`
*  `pNext` must be `NULL`
*  If `pKeysAndDataInfo` is not `NULL`, `pKeysAndDataInfo` must be a valid pointer to a valid `VkPipelineBinaryKeysAndDataKHR` structure
*  If `pipeline` is not dlink:VK_NULL_HANDLE, `pipeline` must be a valid `VkPipeline` handle
*  If `pPipelineCreateInfo` is not `NULL`, `pPipelineCreateInfo` must be a valid pointer to a valid `VkPipelineCreateInfoKHR` structure

## See Also

reflink:VK_KHR_pipeline_binary, `VkPipeline`, `VkPipelineBinaryKeysAndDataKHR`, `VkPipelineCreateInfoKHR`, [VkStructureType](VkStructureType.md), [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineBinaryCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkStructureType](VkStructureType.md), [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md), [vkReleaseCapturedPipelineDataKHR](vkReleaseCapturedPipelineDataKHR.md).
