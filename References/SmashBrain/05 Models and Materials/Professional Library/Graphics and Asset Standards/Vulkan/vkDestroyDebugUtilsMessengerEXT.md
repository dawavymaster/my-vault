---
title: "vkDestroyDebugUtilsMessengerEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkDestroyDebugUtilsMessengerEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroyDebugUtilsMessengerEXT - Destroy a debug messenger object

## C Specification

To destroy a `VkDebugUtilsMessengerEXT` object, call:

```c
void vkDestroyDebugUtilsMessengerEXT(
    VkInstance                                  instance,
    VkDebugUtilsMessengerEXT                    messenger,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `instance` is the instance where the callback was created.
  * `messenger` is the `VkDebugUtilsMessengerEXT` object to destroy.
    `messenger` is an externally synchronized object and must not be
    used on more than one thread at a time.
    This means that `vkDestroyDebugUtilsMessengerEXT` must not be
    called when a callback is active.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

### Valid Usage
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `messenger` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `messenger` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  If `messenger` is not dlink:VK_NULL_HANDLE, `messenger` must be a valid `VkDebugUtilsMessengerEXT` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `messenger` is a valid handle, it must have been created, allocated, or retrieved from `instance`

### {externsynctitle}
* {externsyncprefix} `messenger` must be externally synchronized

The application must ensure that `vkDestroyDebugUtilsMessengerEXT` is
not executed in parallel with any Vulkan command that is also called with
`instance` or child of `instance` as the dispatchable argument.

## See Also

reflink:VK_EXT_debug_utils, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDebugUtilsMessengerEXT`, `VkInstance`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroyDebugUtilsMessengerEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md).
