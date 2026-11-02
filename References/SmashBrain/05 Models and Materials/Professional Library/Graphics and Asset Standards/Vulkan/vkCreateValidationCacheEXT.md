---
title: "vkCreateValidationCacheEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkCreateValidationCacheEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateValidationCacheEXT - Creates a new validation cache

## C Specification

To create validation cache objects, call:

```c
VkResult vkCreateValidationCacheEXT(
    VkDevice                                    device,
    const VkValidationCacheCreateInfoEXT*       pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkValidationCacheEXT*                       pValidationCache);
```

## Parameters

  * `device` is the logical device that creates the validation cache
    object.
  * `pCreateInfo` is a pointer to a [VkValidationCacheCreateInfoEXT](VkValidationCacheCreateInfoEXT.md)
    structure containing the initial parameters for the validation cache
    object.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pValidationCache` is a pointer to a [VkValidationCacheEXT](VkValidationCacheEXT.md)
    handle in which the resulting validation cache object is returned.

## Description

**NOTE**
Applications can track and manage the total host memory size of a
validation cache object using the `pAllocator`.
Applications can limit the amount of data retrieved from a validation cache
object in [vkGetValidationCacheDataEXT](vkGetValidationCacheDataEXT.md).
Implementations should not internally limit the total number of entries
added to a validation cache object or the total host memory consumed.

Once created, a validation cache can be passed to the
[vkCreateShaderModule](vkCreateShaderModule.md) command by adding this object to the
[VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structure's `pNext` chain.
If a [VkShaderModuleValidationCacheCreateInfoEXT](VkShaderModuleValidationCacheCreateInfoEXT.md) object is included in
the [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)::`pNext` chain, and its
`validationCache` field is not dlink:VK_NULL_HANDLE, the implementation
will query it for possible reuse opportunities and update it with new
content.
The use of the validation cache object in these commands is internally
synchronized, and the same validation cache object can be used in multiple
threads simultaneously.

**NOTE**
Implementations should make every effort to limit any critical sections to
the actual accesses to the cache, which is expected to be significantly
shorter than the duration of the [vkCreateShaderModule](vkCreateShaderModule.md) command.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkValidationCacheCreateInfoEXT](VkValidationCacheCreateInfoEXT.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pValidationCache` must be a valid pointer to a [VkValidationCacheEXT](VkValidationCacheEXT.md) handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_validation_cache, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkValidationCacheCreateInfoEXT](VkValidationCacheCreateInfoEXT.md), [VkValidationCacheEXT](VkValidationCacheEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateValidationCacheEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkShaderModuleValidationCacheCreateInfoEXT](VkShaderModuleValidationCacheCreateInfoEXT.md), [VkValidationCacheCreateInfoEXT](VkValidationCacheCreateInfoEXT.md), [VkValidationCacheEXT](VkValidationCacheEXT.md), [vkCreateShaderModule](vkCreateShaderModule.md), [vkGetValidationCacheDataEXT](vkGetValidationCacheDataEXT.md).
