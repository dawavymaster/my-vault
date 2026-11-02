---
title: "vkDestroyDescriptorPool"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkDestroyDescriptorPool

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroyDescriptorPool - Destroy a descriptor pool object

## C Specification

To destroy a descriptor pool, call:

```c
void vkDestroyDescriptorPool(
    VkDevice                                    device,
    VkDescriptorPool                            descriptorPool,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the logical device that destroys the descriptor pool.
  * `descriptorPool` is the descriptor pool to destroy.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

When a pool is destroyed, all descriptor sets allocated from the pool are
implicitly freed and become invalid.
Descriptor sets allocated from a given pool do not need to be freed before
destroying that descriptor pool.

### Valid Usage
  * 
    All submitted commands that refer to `descriptorPool` (via any
    allocated descriptor sets) must have completed execution
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `descriptorPool`
    was created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when
    `descriptorPool` was created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `descriptorPool` is not dlink:VK_NULL_HANDLE, `descriptorPool` must be a valid `VkDescriptorPool` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `descriptorPool` is a valid handle, it must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `descriptorPool` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDescriptorPool`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroyDescriptorPool).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md).
