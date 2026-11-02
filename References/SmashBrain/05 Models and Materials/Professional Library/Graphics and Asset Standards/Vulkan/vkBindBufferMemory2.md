---
title: "vkBindBufferMemory2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkBindBufferMemory2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkBindBufferMemory2 - Bind device memory to buffer objects

## C Specification

To attach memory to buffer objects for one or more buffers at a time, call:

```c
VkResult vkBindBufferMemory2(
    VkDevice                                    device,
    uint32_t                                    bindInfoCount,
    const VkBindBufferMemoryInfo*               pBindInfos);
```

```c
VkResult vkBindBufferMemory2KHR(
    VkDevice                                    device,
    uint32_t                                    bindInfoCount,
    const VkBindBufferMemoryInfo*               pBindInfos);
```

## Parameters

  * `device` is the logical device that owns the buffers and memory.
  * `bindInfoCount` is the number of elements in `pBindInfos`.
  * `pBindInfos` is a pointer to an array of `bindInfoCount`
    [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md) structures describing buffers and memory to
    bind.

## Description

On some implementations, it may be more efficient to batch memory bindings
into a single command.

If the [`maintenance6`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance6) feature is enabled,
this command must attempt to perform all of the memory binding operations
described by `pBindInfos`, and must not early exit on the first
failure.

If any of the memory binding operations described by `pBindInfos` fail,
the [VkResult](VkResult.md) returned by this command must be the return value of any
one of the memory binding operations which did not return `VK_SUCCESS`.

**NOTE**
If the `vkBindBufferMemory2` command failed,
`VkBindMemoryStatus` structures were not included in the `pNext`
chains of each element of `pBindInfos`,
and `bindInfoCount` was greater than one, then the buffers referenced by
`pBindInfos` will be in an indeterminate state, and must not be used.

Applications should destroy these buffers.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pBindInfos` must be a valid pointer to an array of `bindInfoCount` valid [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md) structures
*  `bindInfoCount` must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_bind_memory2, reflink:VK_VERSION_1_1, [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkBindBufferMemory2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md), [VkResult](VkResult.md).
