---
title: "vkDestroyInstance"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# vkDestroyInstance

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroyInstance - Destroy an instance of Vulkan

## C Specification

To destroy an instance, call:

```c
void vkDestroyInstance(
    VkInstance                                  instance,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `instance` is the handle of the instance to destroy.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

Prior to destroying an instance, an application is responsible for
destroying/freeing any Vulkan objects with explicit `vkDestroy`* or
`vkFree`* commands that were created using that instance, or any
[VkPhysicalDevice](VkPhysicalDevice.md) object retrieved from it, as the first parameter of
the corresponding `vkCreate`* or `vkAllocate`* command.

### Valid Usage
  * 
    All child objects that were created with `instance` or with a
    [VkPhysicalDevice](VkPhysicalDevice.md) retrieved from it, and that can be destroyed or
    freed, must have been destroyed or freed prior to destroying
    `instance`
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `instance` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `instance` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  If `instance` is not `NULL`, `instance` must be a valid `VkInstance` handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure

### {externsynctitle}
* {externsyncprefix} `instance` must be externally synchronized
* {externsyncprefix} all [VkPhysicalDevice](VkPhysicalDevice.md) objects enumerated from `instance` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkInstance`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroyInstance).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkPhysicalDevice](VkPhysicalDevice.md).
