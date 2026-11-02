---
title: "PFN_vkReallocationFunction"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# PFN_vkReallocationFunction

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
PFN_vkReallocationFunction - Application-defined memory reallocation function

## C Specification

The type of `pfnReallocation` is:

```c
typedef void* (*PFN_vkReallocationFunction)(
    void*                                       pUserData,
    void*                                       pOriginal,
    size_t                                      size,
    size_t                                      alignment,
    VkSystemAllocationScope                     allocationScope);

```

## Parameters

  * `pUserData` is the value specified for
    [VkAllocationCallbacks](VkAllocationCallbacks.md)::`pUserData` in the allocator specified
    by the application.
  * `pOriginal` must be either `NULL` or a pointer previously returned
    by `pfnReallocation` or `pfnAllocation` of a compatible
    allocator.
  * `size` is the size in bytes of the requested allocation.
  * `alignment` is the requested alignment of the allocation in bytes
    and must be a power of two.
  * `allocationScope` is a [VkSystemAllocationScope](VkSystemAllocationScope.md) value
    specifying the allocation scope of the lifetime of the allocation, as
    described [here](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-host-allocation-scope).

## Description

If the reallocation was successful, `pfnReallocation` must return an
allocation with enough space for `size` bytes, and the contents of the
original allocation from bytes zero to $min(original size, new size) -
1$ must be preserved in the returned allocation.
If `size` is larger than the old size, the contents of the additional
space are undefined:.
If satisfying these requirements involves creating a new allocation, then
the old allocation should be freed.

If `pOriginal` is `NULL`, then `pfnReallocation` must behave
equivalently to a call to tlink:PFN_vkAllocationFunction with the same
parameter values (without `pOriginal`).

If `size` is zero, then `pfnReallocation` must behave equivalently
to a call to tlink:PFN_vkFreeFunction with the same `pUserData`
parameter value, and `pMemory` equal to `pOriginal`.

If `pOriginal` is non-`NULL`, the implementation must ensure that
`alignment` is equal to the `alignment` used to originally allocate
`pOriginal`.

If this function fails and `pOriginal` is non-`NULL` the application
must not free the old allocation.

`pfnReallocation` must follow the same
link:vkAllocationFunction_return_rules.html[rules for return values as
`PFN_vkAllocationFunction`^].

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkSystemAllocationScope](VkSystemAllocationScope.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#PFN_vkReallocationFunction).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkSystemAllocationScope](VkSystemAllocationScope.md).
