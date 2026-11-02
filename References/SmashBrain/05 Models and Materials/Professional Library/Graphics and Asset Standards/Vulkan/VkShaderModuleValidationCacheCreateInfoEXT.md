---
title: "VkShaderModuleValidationCacheCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkShaderModuleValidationCacheCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkShaderModuleValidationCacheCreateInfoEXT - Specify validation cache to use during shader module creation

## C Specification

To use a [VkValidationCacheEXT](VkValidationCacheEXT.md) to cache shader validation results, add
a `VkShaderModuleValidationCacheCreateInfoEXT` structure to the
`pNext` chain of the [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structure,
specifying the cache object to use.

The `VkShaderModuleValidationCacheCreateInfoEXT` structure is defined
as:

```c
typedef struct VkShaderModuleValidationCacheCreateInfoEXT {
    VkStructureType         sType;
    const void*             pNext;
    VkValidationCacheEXT    validationCache;
} VkShaderModuleValidationCacheCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `validationCache` is the validation cache object from which the
    results of prior validation attempts will be written, and to which new
    validation results for this `VkShaderModule` will be written (if not
    already present).
    The implementation must not access this object outside of the duration
    of the command this structure is passed to.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SHADER_MODULE_VALIDATION_CACHE_CREATE_INFO_EXT`
*  `validationCache` must be a valid [VkValidationCacheEXT](VkValidationCacheEXT.md) handle

### Structure Chaining
Extends the structures::
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)
  * [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)

## See Also

reflink:VK_EXT_validation_cache, [VkStructureType](VkStructureType.md), [VkValidationCacheEXT](VkValidationCacheEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkShaderModuleValidationCacheCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkStructureType](VkStructureType.md), [VkValidationCacheEXT](VkValidationCacheEXT.md).
