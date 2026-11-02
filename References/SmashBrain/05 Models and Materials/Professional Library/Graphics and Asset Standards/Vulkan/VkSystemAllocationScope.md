---
title: "VkSystemAllocationScope"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkSystemAllocationScope

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSystemAllocationScope - Allocation scope

## C Specification

Each allocation has an _allocation scope_ defining its lifetime and which
object it is associated with.
Possible values passed to the `allocationScope` parameter of the
callback functions specified by [VkAllocationCallbacks](VkAllocationCallbacks.md), indicating the
allocation scope, are:

```c
typedef enum VkSystemAllocationScope {
    VK_SYSTEM_ALLOCATION_SCOPE_COMMAND = 0,
    VK_SYSTEM_ALLOCATION_SCOPE_OBJECT = 1,
    VK_SYSTEM_ALLOCATION_SCOPE_CACHE = 2,
    VK_SYSTEM_ALLOCATION_SCOPE_DEVICE = 3,
    VK_SYSTEM_ALLOCATION_SCOPE_INSTANCE = 4,
} VkSystemAllocationScope;
```

## Description

  * `VK_SYSTEM_ALLOCATION_SCOPE_COMMAND` specifies that the allocation
    is scoped to the duration of the Vulkan command.
  * `VK_SYSTEM_ALLOCATION_SCOPE_OBJECT` specifies that the allocation is
    scoped to the lifetime of the Vulkan object that is being created or
    used.
  * `VK_SYSTEM_ALLOCATION_SCOPE_CACHE` specifies that the allocation is
    scoped to the lifetime of a [VkPipelineCache](VkPipelineCache.md)
    or [VkValidationCacheEXT](VkValidationCacheEXT.md)
    object.
  * `VK_SYSTEM_ALLOCATION_SCOPE_DEVICE` specifies that the allocation is
    scoped to the lifetime of the Vulkan device.
  * `VK_SYSTEM_ALLOCATION_SCOPE_INSTANCE` specifies that the allocation
    is scoped to the lifetime of the Vulkan instance.

Most Vulkan commands operate on a single object, or there is a sole object
that is being created or manipulated.
When an allocation uses an allocation scope of
`VK_SYSTEM_ALLOCATION_SCOPE_OBJECT` or
`VK_SYSTEM_ALLOCATION_SCOPE_CACHE`, the allocation is scoped to the
object being created or manipulated.

When an implementation requires host memory, it will make callbacks to the
application using the most specific allocator and allocation scope
available:

  * If an allocation is scoped to the duration of a command, the allocator
    will use the `VK_SYSTEM_ALLOCATION_SCOPE_COMMAND` allocation scope.
    The most specific allocator available is used: if the object being
    created or manipulated has an allocator, that object's allocator will be
    used, else if the parent `VkDevice` has an allocator it will be
    used, else if the parent `VkInstance` has an allocator it will be
    used.
    Else,
  * If an allocation is associated with a
    [VkValidationCacheEXT](VkValidationCacheEXT.md) or
    [VkPipelineCache](VkPipelineCache.md) object, the allocator will use the
    `VK_SYSTEM_ALLOCATION_SCOPE_CACHE` allocation scope.
    The most specific allocator available is used (cache, else device, else
    instance).
    Else,
  * If an allocation is scoped to the lifetime of an object, that object is
    being created or manipulated by the command, and that object's type is
    not `VkDevice` or `VkInstance`, the allocator will use an
    allocation scope of `VK_SYSTEM_ALLOCATION_SCOPE_OBJECT`.
    The most specific allocator available is used (object, else device, else
    instance).
    Else,
  * If an allocation is scoped to the lifetime of a device, the allocator
    will use an allocation scope of `VK_SYSTEM_ALLOCATION_SCOPE_DEVICE`.
    The most specific allocator available is used (device, else instance).
    Else,
  * If the allocation is scoped to the lifetime of an instance and the
    instance has an allocator, its allocator will be used with an allocation
    scope of `VK_SYSTEM_ALLOCATION_SCOPE_INSTANCE`.
  * Otherwise an implementation will allocate memory through an alternative
    mechanism that is unspecified.

## See Also

tlink:PFN_vkAllocationFunction, tlink:PFN_vkInternalAllocationNotification, tlink:PFN_vkInternalFreeNotification, tlink:PFN_vkReallocationFunction, reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSystemAllocationScope).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkPipelineCache](VkPipelineCache.md), [VkValidationCacheEXT](VkValidationCacheEXT.md).
