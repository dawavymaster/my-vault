---
title: "vkGetPipelineExecutableInternalRepresentationsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetPipelineExecutableInternalRepresentationsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPipelineExecutableInternalRepresentationsKHR - Get internal representations of the pipeline executable

## C Specification

Each pipeline executable may have one or more text or binary internal
representations associated with it which are generated as part of the
compile process.
These may include the final shader assembly, a binary form of the compiled
shader, or the shader compiler's internal representation at any number of
intermediate compile steps.
To query the internal representations associated with a pipeline executable,
call:

```c
VkResult vkGetPipelineExecutableInternalRepresentationsKHR(
    VkDevice                                    device,
    const VkPipelineExecutableInfoKHR*          pExecutableInfo,
    uint32_t*                                   pInternalRepresentationCount,
    VkPipelineExecutableInternalRepresentationKHR* pInternalRepresentations);
```

## Parameters

  * `device` is the device that created the pipeline.
  * `pExecutableInfo` describes the pipeline executable being queried.
  * `pInternalRepresentationCount` is a pointer to an integer related to
    the number of internal representations available or queried, as
    described below.
  * `pInternalRepresentations` is either `NULL` or a pointer to an array
    of [VkPipelineExecutableInternalRepresentationKHR](VkPipelineExecutableInternalRepresentationKHR.md) structures.

## Description

If `pInternalRepresentations` is `NULL`, then the number of internal
representations associated with the pipeline executable is returned in
`pInternalRepresentationCount`.
Otherwise, `pInternalRepresentationCount` must point to a variable set
by the application to the number of elements in the
`pInternalRepresentations` array, and on return the variable is
overwritten with the number of structures actually written to
`pInternalRepresentations`.
If `pInternalRepresentationCount` is less than the number of internal
representations associated with the pipeline executable, at most
`pInternalRepresentationCount` structures will be written, and
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the available representations were returned.

While the details of the internal representations remain
implementation-dependent, the implementation should order the internal
representations in the order in which they occur in the compiled pipeline
with the final shader assembly (if any) last.

### Valid Usage
  * 
    The [`pipelineExecutableInfo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineExecutableInfo)
    feature must be enabled
  * 
    The `pipeline` member of `pExecutableInfo` must have been
    created with `device`
  * 
    The `pipeline` member of `pExecutableInfo` must have been
    created with
    `VK_PIPELINE_CREATE_CAPTURE_INTERNAL_REPRESENTATIONS_BIT_KHR`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pExecutableInfo` must be a valid pointer to a valid `VkPipelineExecutableInfoKHR` structure
*  `pInternalRepresentationCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pInternalRepresentationCount` is not `0`, and `pInternalRepresentations` is not `NULL`, `pInternalRepresentations` must be a valid pointer to an array of `pInternalRepresentationCount` [VkPipelineExecutableInternalRepresentationKHR](VkPipelineExecutableInternalRepresentationKHR.md) structures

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

reflink:VK_KHR_pipeline_executable_properties, `VkDevice`, `VkPipelineExecutableInfoKHR`, [VkPipelineExecutableInternalRepresentationKHR](VkPipelineExecutableInternalRepresentationKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPipelineExecutableInternalRepresentationsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineExecutableInternalRepresentationKHR](VkPipelineExecutableInternalRepresentationKHR.md), [VkResult](VkResult.md).
