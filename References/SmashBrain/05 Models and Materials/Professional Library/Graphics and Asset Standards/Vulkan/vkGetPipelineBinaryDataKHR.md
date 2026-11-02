---
title: "vkGetPipelineBinaryDataKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetPipelineBinaryDataKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPipelineBinaryDataKHR - Get the data store from a pipeline binary

## C Specification

Data can be retrieved from a pipeline binary object using the command:

```c
VkResult vkGetPipelineBinaryDataKHR(
    VkDevice                                    device,
    const VkPipelineBinaryDataInfoKHR*          pInfo,
    VkPipelineBinaryKeyKHR*                     pPipelineBinaryKey,
    size_t*                                     pPipelineBinaryDataSize,
    void*                                       pPipelineBinaryData);
```

## Parameters

  * `device` is the logical device that created the pipeline binary.
  * `pInfo` is a pointer to a `VkPipelineBinaryDataInfoKHR`
    structure which describes the pipeline binary to get data from.
  * `pPipelineBinaryKey` is a pointer to a [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md)
    structure where the key for this binary will be written.
  * `pPipelineBinaryDataSize` is a pointer to a `size_t` value
    related to the amount of data in the pipeline binary, as described
    below.
  * `pPipelineBinaryData` is either `NULL` or a pointer to a buffer.

## Description

If `pPipelineBinaryData` is `NULL`, then the size of the data, in bytes,
that is required to store the binary is returned in
`pPipelineBinaryDataSize`.
Otherwise, `pPipelineBinaryDataSize` must contain the size of the
buffer, in bytes, pointed to by `pPipelineBinaryData`, and on return
`pPipelineBinaryDataSize` is overwritten with the size of the data, in
bytes, that is required to store the binary.
If `pPipelineBinaryDataSize` is less than the size that is required to
store the binary, nothing is written to `pPipelineBinaryData` and
`VK_ERROR_NOT_ENOUGH_SPACE_KHR` will be returned, instead of
`VK_SUCCESS`.

If the call returns one of the success return codes, the pipeline binary key
is written to `pPipelineBinaryKey`, regardless of whether
`pPipelineBinaryData` is `NULL` or not.

If [pipelineBinaryCompressedData](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-pipelineBinaryCompressedData) is
`VK_FALSE`, implementations should not return compressed pipeline
binary data to the application.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid `VkPipelineBinaryDataInfoKHR` structure
*  `pPipelineBinaryKey` must be a valid pointer to a [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md) structure
*  `pPipelineBinaryDataSize` must be a valid pointer to a `size_t` value
*  If the value referenced by `pPipelineBinaryDataSize` is not `0`, and `pPipelineBinaryData` is not `NULL`, `pPipelineBinaryData` must be a valid pointer to an array of `pPipelineBinaryDataSize` bytes

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_NOT_ENOUGH_SPACE_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_pipeline_binary, `VkDevice`, `VkPipelineBinaryDataInfoKHR`, [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPipelineBinaryDataKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md), [VkResult](VkResult.md).
