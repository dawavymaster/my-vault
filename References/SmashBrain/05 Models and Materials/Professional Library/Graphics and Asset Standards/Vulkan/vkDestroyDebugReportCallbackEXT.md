---
title: "vkDestroyDebugReportCallbackEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# vkDestroyDebugReportCallbackEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroyDebugReportCallbackEXT - Destroy a debug report callback object

## C Specification

To destroy a `VkDebugReportCallbackEXT` object, call:

```c
void vkDestroyDebugReportCallbackEXT(
    VkInstance                                  instance,
    VkDebugReportCallbackEXT                    callback,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `instance` is the instance where the callback was created.
  * `callback` is the `VkDebugReportCallbackEXT` object to destroy.
    `callback` is an externally synchronized object and must not be
    used on more than one thread at a time.
    This means that `vkDestroyDebugReportCallbackEXT` must not be
    called when a callback is active.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

### Valid Usage
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `callback` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `callback` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  If `callback` is not dlink:VK_NULL_HANDLE, `callback` must be a valid `VkDebugReportCallbackEXT` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `callback` is a valid handle, it must have been created, allocated, or retrieved from `instance`

### {externsynctitle}
* {externsyncprefix} `callback` must be externally synchronized

## See Also

reflink:VK_EXT_debug_report, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDebugReportCallbackEXT`, `VkInstance`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroyDebugReportCallbackEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md).
