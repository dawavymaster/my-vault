---
title: "PFN_vkAllocationFunction"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# PFN_vkAllocationFunction

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
PFN_vkAllocationFunction - Application-defined memory allocation function

## C Specification

The type of `pfnAllocation` is:

```c
typedef void* (*PFN_vkAllocationFunction)(
    void*                                       pUserData,
    size_t                                      size,
    size_t                                      alignment,
    VkSystemAllocationScope                     allocationScope);

```

## Parameters

  * `pUserData` is the value specified for
    [VkAllocationCallbacks](VkAllocationCallbacks.md)::`pUserData` in the allocator specified
    by the application.
  * `size` is the size in bytes of the requested allocation.
  * `alignment` is the requested alignment of the allocation in bytes
    and must be a power of two.
  * `allocationScope` is a [VkSystemAllocationScope](VkSystemAllocationScope.md) value
    specifying the allocation scope of the lifetime of the allocation, as
    described [here](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-host-allocation-scope).

## Description

If `pfnAllocation` is unable to allocate the requested memory, it must
return `NULL`.
If the allocation was successful, it must return a valid pointer to memory
allocation containing at least `size` bytes, and with the pointer value
being a multiple of `alignment`.

**NOTE**
Correct Vulkan operation cannot be assumed if the application does not
follow these rules.

For example, `pfnAllocation` (or `pfnReallocation`) could cause
termination of running Vulkan instance(s) on a failed allocation for
debugging purposes, either directly or indirectly.
In these circumstances, it cannot be assumed that any part of any affected
`VkInstance` objects are going to operate correctly (even
[vkDestroyInstance](vkDestroyInstance.md)), and the application must ensure it cleans up
properly via other means (e.g. process termination).

If `pfnAllocation` returns `NULL`, and if the implementation is unable
to continue correct processing of the current command without the requested
allocation, it must treat this as a runtime error, and generate
`VK_ERROR_OUT_OF_HOST_MEMORY` at the appropriate time for the command in
which the condition was detected, as described in [Return Codes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-errorcodes).

If the implementation is able to continue correct processing of the current
command without the requested allocation, then it may do so, and must not
generate `VK_ERROR_OUT_OF_HOST_MEMORY` as a result of this failed
allocation.

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkSystemAllocationScope](VkSystemAllocationScope.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#PFN_vkAllocationFunction).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkSystemAllocationScope](VkSystemAllocationScope.md), [vkDestroyInstance](vkDestroyInstance.md).
