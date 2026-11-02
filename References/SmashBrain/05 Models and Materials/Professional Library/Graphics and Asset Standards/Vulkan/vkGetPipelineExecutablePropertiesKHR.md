---
title: "vkGetPipelineExecutablePropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetPipelineExecutablePropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPipelineExecutablePropertiesKHR - Get the executables associated with a pipeline

## C Specification

When a pipeline is created, its state and shaders are compiled into zero or
more device-specific executables, which are used when executing commands
against that pipeline.
To query the properties of these pipeline executables, call:

```c
VkResult vkGetPipelineExecutablePropertiesKHR(
    VkDevice                                    device,
    const VkPipelineInfoKHR*                    pPipelineInfo,
    uint32_t*                                   pExecutableCount,
    VkPipelineExecutablePropertiesKHR*          pProperties);
```

## Parameters

  * `device` is the device that created the pipeline.
  * `pPipelineInfo` describes the pipeline being queried.
  * `pExecutableCount` is a pointer to an integer related to the number
    of pipeline executables available or queried, as described below.
  * `pProperties` is either `NULL` or a pointer to an array of
    [VkPipelineExecutablePropertiesKHR](VkPipelineExecutablePropertiesKHR.md) structures.

## Description

If `pProperties` is `NULL`, then the number of pipeline executables
associated with the pipeline is returned in `pExecutableCount`.
Otherwise, `pExecutableCount` must point to a variable set by the
application to the number of elements in the `pProperties` array, and on
return the variable is overwritten with the number of structures actually
written to `pProperties`.
If `pExecutableCount` is less than the number of pipeline executables
associated with the pipeline, at most `pExecutableCount` structures will
be written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available properties were
returned.

### Valid Usage
  * 
    The [`pipelineExecutableInfo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineExecutableInfo)
    feature must be enabled
  * 
    The `pipeline` member of `pPipelineInfo` must have been created
    with `device`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pPipelineInfo` must be a valid pointer to a valid `VkPipelineInfoKHR` structure
*  `pExecutableCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pExecutableCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pExecutableCount` [VkPipelineExecutablePropertiesKHR](VkPipelineExecutablePropertiesKHR.md) structures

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

reflink:VK_KHR_pipeline_executable_properties, `VkDevice`, [VkPipelineExecutablePropertiesKHR](VkPipelineExecutablePropertiesKHR.md), `VkPipelineInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPipelineExecutablePropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineExecutablePropertiesKHR](VkPipelineExecutablePropertiesKHR.md), [VkResult](VkResult.md).
