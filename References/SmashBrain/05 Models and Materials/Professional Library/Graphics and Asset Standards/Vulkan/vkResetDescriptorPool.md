---
title: "vkResetDescriptorPool"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkResetDescriptorPool

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkResetDescriptorPool - Resets a descriptor pool object

## C Specification

To return all descriptor sets allocated from a given pool to the pool,
rather than freeing individual descriptor sets, call:

```c
VkResult vkResetDescriptorPool(
    VkDevice                                    device,
    VkDescriptorPool                            descriptorPool,
    VkDescriptorPoolResetFlags                  flags);
```

## Parameters

  * `device` is the logical device that owns the descriptor pool.
  * `descriptorPool` is the descriptor pool to be reset.
  * `flags` is reserved for future use.

## Description

Resetting a descriptor pool recycles all of the resources from all of the
descriptor sets allocated from the descriptor pool back to the descriptor
pool, and the descriptor sets are implicitly freed.

### Valid Usage
  * 
    All uses of `descriptorPool` (via any allocated descriptor sets)
    must have completed execution

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `descriptorPool` must be a valid `VkDescriptorPool` handle
*  `flags` must be `0`
*  `descriptorPool` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `descriptorPool` must be externally synchronized
* {externsyncprefix} any `VkDescriptorSet` objects allocated from `descriptorPool` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDescriptorPool`, tlink:VkDescriptorPoolResetFlags, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkResetDescriptorPool).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
