---
title: "VkPipelineBinaryHandlesInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineBinaryHandlesInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineBinaryHandlesInfoKHR - Structure containing newly created pipeline binaries

## C Specification

The `VkPipelineBinaryHandlesInfoKHR` structure is defined as:

```c
typedef struct VkPipelineBinaryHandlesInfoKHR {
    VkStructureType         sType;
    const void*             pNext;
    uint32_t                pipelineBinaryCount;
    VkPipelineBinaryKHR*    pPipelineBinaries;
} VkPipelineBinaryHandlesInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pipelineBinaryCount` is the number of binaries associated with this
    pipeline or the number of entries in the `pPipelineBinaries` array.
  * `pPipelineBinaries` is `NULL` or a pointer to an array of
    [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md) handles in which the resulting pipeline
    binaries are returned.

## Description

If `pPipelineBinaries` is `NULL`, the number of binaries that would be
created is returned in `pipelineBinaryCount`.
Otherwise, `pipelineBinaryCount` must be the number of entries in the
`pPipelineBinaries` array, and on return from
[vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md) `pipelineBinaryCount` is overwritten
with the number of handles actually written to `pPipelineBinaries`.
If the value of `pipelineBinaryCount` is less than the number of
binaries that would have been created, at most `pipelineBinaryCount`
handles will be written to `pPipelineBinaries` and `VK_INCOMPLETE`
will be returned instead of `VK_SUCCESS`, to indicate that
`pPipelineBinaries` was not large enough to create all the binaries.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_BINARY_HANDLES_INFO_KHR`
*  `pNext` must be `NULL`
*  If `pipelineBinaryCount` is not `0`, and `pPipelineBinaries` is not `NULL`, `pPipelineBinaries` must be a valid pointer to an array of `pipelineBinaryCount` [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md) handles

## See Also

reflink:VK_KHR_pipeline_binary, [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md), [VkStructureType](VkStructureType.md), [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineBinaryHandlesInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md), [VkStructureType](VkStructureType.md), [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md).
