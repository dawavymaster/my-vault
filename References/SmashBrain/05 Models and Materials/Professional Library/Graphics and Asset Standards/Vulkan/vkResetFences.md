---
title: "vkResetFences"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkResetFences

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkResetFences - Resets one or more fence objects

## C Specification

To set the state of fences to unsignaled from the host, call:

```c
VkResult vkResetFences(
    VkDevice                                    device,
    uint32_t                                    fenceCount,
    const VkFence*                              pFences);
```

## Parameters

  * `device` is the logical device that owns the fences.
  * `fenceCount` is the number of fences to reset.
  * `pFences` is a pointer to an array of fence handles to reset.

## Description

If any member of `pFences` currently has its
[payload imported](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-fences-importing) with temporary
permanence, that fence's prior permanent payload is first restored.
The remaining operations described therefore operate on the restored
payload.

When `vkResetFences` is executed on the host, it defines a _fence
unsignal operation_ for each fence, which resets the fence to the unsignaled
state.

If any member of `pFences` is already in the unsignaled state when
`vkResetFences` is executed, then `vkResetFences` has no effect on
that fence.

### Valid Usage
  * 
    Each element of `pFences` must not be currently associated with any
    queue command that has not yet completed execution on that queue

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pFences` must be a valid pointer to an array of `fenceCount` valid [VkFence](VkFence.md) handles
*  `fenceCount` must be greater than `0`
*  Each element of `pFences` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} each member of `pFences` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, [VkFence](VkFence.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkResetFences).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFence](VkFence.md), [VkResult](VkResult.md).
