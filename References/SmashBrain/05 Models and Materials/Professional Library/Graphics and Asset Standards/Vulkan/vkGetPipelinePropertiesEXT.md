---
title: "vkGetPipelinePropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetPipelinePropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPipelinePropertiesEXT - Query pipeline properties

## C Specification

To query the pipeline properties call:

```c
VkResult vkGetPipelinePropertiesEXT(
    VkDevice                                    device,
    const VkPipelineInfoKHR*                    pPipelineInfo,
    VkBaseOutStructure*                         pPipelineProperties);
```

## Parameters

  * `device` is the logical device that created the pipeline.
  * `pPipelineInfo` is a pointer to a `VkPipelineInfoEXT` structure
    which describes the pipeline being queried.
  * `pPipelineProperties` is a pointer to a `VkBaseOutStructure`
    structure in which the pipeline properties will be written.

## Description

To query a pipeline's `pipelineIdentifier` pass a
`VkPipelinePropertiesIdentifierEXT` structure in
`pPipelineProperties`.
Each pipeline is associated with a `pipelineIdentifier` and the
identifier is implementation specific.

### Valid Usage
  * 
    The `pipeline` member of `pPipelineInfo` must have been created
    with `device`
  * 
    `pPipelineProperties` must be a valid pointer to a
    `VkPipelinePropertiesIdentifierEXT` structure
  * 
    The [`pipelinePropertiesIdentifier`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelinePropertiesIdentifier) feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pPipelineInfo` must be a valid pointer to a valid `VkPipelineInfoKHR` structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_pipeline_properties, `VkBaseOutStructure`, `VkDevice`, `VkPipelineInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPipelinePropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
