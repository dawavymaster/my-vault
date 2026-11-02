---
title: "vkGetPipelineKeyKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetPipelineKeyKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPipelineKeyKHR - Generate the pipeline key from pipeline creation info

## C Specification

To generate the key for a particular pipeline creation info, call:

```c
VkResult vkGetPipelineKeyKHR(
    VkDevice                                    device,
    const VkPipelineCreateInfoKHR*              pPipelineCreateInfo,
    VkPipelineBinaryKeyKHR*                     pPipelineKey);
```

## Parameters

  * `device` is the logical device that creates the pipeline object.
  * `pPipelineCreateInfo` is `NULL` or a pointer to a
    `VkPipelineCreateInfoKHR` structure.
  * `pPipelineKey` is a pointer to a [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md)
    structure in which the resulting key is returned.

## Description

If `pPipelineCreateInfo` is `NULL`, then the implementation must return
the global key that applies to all pipelines.
If the key obtained in this way changes between saving and restoring data
obtained from [vkGetPipelineBinaryDataKHR](vkGetPipelineBinaryDataKHR.md) in a different
`VkDevice`, then the application must assume that the restored data is
invalid and cannot be passed to [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md).
Otherwise the application can assume the data is still valid.

If `pPipelineCreateInfo` is not `NULL`, the key obtained functions as a
method to compare two pipeline creation info structures.
Implementations may not compare parts of a pipeline creation info which
would not contribute to the final binary output.
If a shader module identifier is used instead of a shader module, the
`pPipelineKey` generated must be equal to the key generated when using
the shader module from which the identifier was queried.
If the content of two `pPipelineKey` are equal, pipelines created with
the two `pPipelineCreateInfo`->pNext create infos must produce the same
[VkPipelineBinaryKHR](VkPipelineBinaryKHR.md) contents.

The pipeline key is distinct from pipeline binary key.
Pipeline binary keys can only be obtained after compilation.
The pipeline key is intended to optionally allow associating pipeline create
info with multiple pipeline binary keys.

### Valid Usage
  * 
    The `pNext` chain of `pPipelineCreateInfo` must not set
    [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` to a value greater than
    `0`
### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `pPipelineCreateInfo` is not `NULL`, `pPipelineCreateInfo` must be a valid pointer to a valid `VkPipelineCreateInfoKHR` structure
*  `pPipelineKey` must be a valid pointer to a [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_pipeline_binary, `VkDevice`, [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md), `VkPipelineCreateInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPipelineKeyKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineBinaryKHR](VkPipelineBinaryKHR.md), [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md), [VkResult](VkResult.md), [vkCreatePipelineBinariesKHR](vkCreatePipelineBinariesKHR.md), [vkGetPipelineBinaryDataKHR](vkGetPipelineBinaryDataKHR.md).
