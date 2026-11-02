---
title: "vkCreateShaderModule"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkCreateShaderModule

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateShaderModule - Creates a new shader module object

## C Specification

To create a shader module, call:

```c
VkResult vkCreateShaderModule(
    VkDevice                                    device,
    const VkShaderModuleCreateInfo*             pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkShaderModule*                             pShaderModule);
```

## Parameters

  * `device` is the logical device that creates the shader module.
  * `pCreateInfo` is a pointer to a [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)
    structure.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pShaderModule` is a pointer to a `VkShaderModule` handle in
    which the resulting shader module object is returned.

## Description

Once a shader module has been created, any entry points it contains can be
used in pipeline shader stages as described in [Compute
Pipelines](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-compute)
and [Graphics Pipelines](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics)
.

**NOTE**
If
the [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5) feature
is enabled, shader module creation can be omitted entirely.
Instead, applications should provide the [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)
structure directly in to pipeline creation by chaining it to
[VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md).
This avoids the overhead of creating and managing an additional object.

### Valid Usage
  * 
    If `pCreateInfo` is not `NULL`, `pCreateInfo`->pNext must be
    `NULL`
    or a pointer to a valid instance of
    * [VkShaderModuleValidationCacheCreateInfoEXT](VkShaderModuleValidationCacheCreateInfoEXT.md)
    * [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pShaderModule` must be a valid pointer to a `VkShaderModule` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_SHADER_NV`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkShaderModule`, [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateShaderModule).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkResult](VkResult.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkShaderModuleValidationCacheCreateInfoEXT](VkShaderModuleValidationCacheCreateInfoEXT.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md).
