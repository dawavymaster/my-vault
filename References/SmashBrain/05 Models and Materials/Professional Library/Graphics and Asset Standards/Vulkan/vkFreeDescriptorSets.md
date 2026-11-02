---
title: "vkFreeDescriptorSets"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkFreeDescriptorSets

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkFreeDescriptorSets - Free one or more descriptor sets

## C Specification

To free allocated descriptor sets, call:

```c
VkResult vkFreeDescriptorSets(
    VkDevice                                    device,
    VkDescriptorPool                            descriptorPool,
    uint32_t                                    descriptorSetCount,
    const VkDescriptorSet*                      pDescriptorSets);
```

## Parameters

  * `device` is the logical device that owns the descriptor pool.
  * `descriptorPool` is the descriptor pool from which the descriptor
    sets were allocated.
  * `descriptorSetCount` is the number of elements in the
    `pDescriptorSets` array.
  * `pDescriptorSets` is a pointer to an array of handles to
    `VkDescriptorSet` objects.

## Description

After calling `vkFreeDescriptorSets`, all descriptor sets in
`pDescriptorSets` are invalid.

### Valid Usage
  * 
    All submitted commands that refer to any element of
    `pDescriptorSets` must have completed execution
  * 
    `pDescriptorSets` must be a valid pointer to an array of
    `descriptorSetCount` `VkDescriptorSet` handles, each element of
    which must either be a valid handle or dlink:VK_NULL_HANDLE
  * 
    `descriptorPool` must have been created with the
    `VK_DESCRIPTOR_POOL_CREATE_FREE_DESCRIPTOR_SET_BIT` flag

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `descriptorPool` must be a valid `VkDescriptorPool` handle
*  `descriptorSetCount` must be greater than `0`
*  `descriptorPool` must have been created, allocated, or retrieved from `device`
*  Each element of `pDescriptorSets` that is a valid handle must have been created, allocated, or retrieved from `descriptorPool`

### {externsynctitle}
* {externsyncprefix} `descriptorPool` must be externally synchronized
* {externsyncprefix} each member of `pDescriptorSets` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDescriptorPool`, `VkDescriptorSet`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkFreeDescriptorSets).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
