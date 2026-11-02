---
title: "vkMergeValidationCachesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkMergeValidationCachesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkMergeValidationCachesEXT - Combine the data stores of validation caches

## C Specification

Validation cache objects can be merged using the command:

```c
VkResult vkMergeValidationCachesEXT(
    VkDevice                                    device,
    VkValidationCacheEXT                        dstCache,
    uint32_t                                    srcCacheCount,
    const VkValidationCacheEXT*                 pSrcCaches);
```

## Parameters

  * `device` is the logical device that owns the validation cache
    objects.
  * `dstCache` is the handle of the validation cache to merge results
    into.
  * `srcCacheCount` is the length of the `pSrcCaches` array.
  * `pSrcCaches` is a pointer to an array of validation cache handles,
    which will be merged into `dstCache`.
    The previous contents of `dstCache` are included after the merge.

## Description

**NOTE**
The details of the merge operation are implementation-dependent, but
implementations should merge the contents of the specified validation
caches and prune duplicate entries.

### Valid Usage
  * 
    `dstCache` must not appear in the list of source caches

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `dstCache` must be a valid [VkValidationCacheEXT](VkValidationCacheEXT.md) handle
*  `pSrcCaches` must be a valid pointer to an array of `srcCacheCount` valid [VkValidationCacheEXT](VkValidationCacheEXT.md) handles
*  `srcCacheCount` must be greater than `0`
*  `dstCache` must have been created, allocated, or retrieved from `device`
*  Each element of `pSrcCaches` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `dstCache` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_validation_cache, `VkDevice`, [VkValidationCacheEXT](VkValidationCacheEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkMergeValidationCachesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkValidationCacheEXT](VkValidationCacheEXT.md).
