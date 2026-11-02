---
title: "vkGetMemoryFdKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkGetMemoryFdKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetMemoryFdKHR - Get a POSIX file descriptor for a memory object

## C Specification

To export a POSIX file descriptor referencing the payload of a Vulkan device
memory object, call:

```c
VkResult vkGetMemoryFdKHR(
    VkDevice                                    device,
    const VkMemoryGetFdInfoKHR*                 pGetFdInfo,
    int*                                        pFd);
```

## Parameters

  * `device` is the logical device that created the device memory being
    exported.
  * `pGetFdInfo` is a pointer to a [VkMemoryGetFdInfoKHR](VkMemoryGetFdInfoKHR.md) structure
    containing parameters of the export operation.
  * `pFd` will return a file descriptor referencing the payload of the
    device memory object.

## Description

Each call to `vkGetMemoryFdKHR` must create a new file descriptor
holding a reference to the memory object's payload and transfer ownership of
the file descriptor to the application.
To avoid leaking resources, the application must release ownership of the
file descriptor using the `close` system call when it is no longer
needed, or by importing a Vulkan memory object from it.
Where supported by the operating system, the implementation must set the
file descriptor to be closed automatically when an `execve` system call
is made.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pGetFdInfo` must be a valid pointer to a valid [VkMemoryGetFdInfoKHR](VkMemoryGetFdInfoKHR.md) structure
*  `pFd` must be a valid pointer to an `int` value

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_external_memory_fd, `VkDevice`, [VkMemoryGetFdInfoKHR](VkMemoryGetFdInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetMemoryFdKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryGetFdInfoKHR](VkMemoryGetFdInfoKHR.md), [VkResult](VkResult.md).
