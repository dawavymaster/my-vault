---
title: "vkGetSemaphoreFdKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkGetSemaphoreFdKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetSemaphoreFdKHR - Get a POSIX file descriptor handle for a semaphore

## C Specification

To export a POSIX file descriptor representing the payload of a semaphore,
call:

```c
VkResult vkGetSemaphoreFdKHR(
    VkDevice                                    device,
    const VkSemaphoreGetFdInfoKHR*              pGetFdInfo,
    int*                                        pFd);
```

## Parameters

  * `device` is the logical device that created the semaphore being
    exported.
  * `pGetFdInfo` is a pointer to a [VkSemaphoreGetFdInfoKHR](VkSemaphoreGetFdInfoKHR.md)
    structure containing parameters of the export operation.
  * `pFd` will return the file descriptor representing the semaphore
    payload.

## Description

Each call to `vkGetSemaphoreFdKHR` must create a new file descriptor
and transfer ownership of it to the application.
To avoid leaking resources, the application must release ownership of the
file descriptor when it is no longer needed.

**NOTE**
Ownership can be released in many ways.
For example, the application can call `close`() on the file descriptor,
or transfer ownership back to Vulkan by using the file descriptor to import
a semaphore payload.
Where supported by the operating system, the implementation must set the
file descriptor to be closed automatically when an `execve` system call
is made.

Exporting a file descriptor from a semaphore may have side effects
depending on the transference of the specified handle type, as described in
[Importing Semaphore State](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-importing).

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pGetFdInfo` must be a valid pointer to a valid [VkSemaphoreGetFdInfoKHR](VkSemaphoreGetFdInfoKHR.md) structure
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

reflink:VK_KHR_external_semaphore_fd, `VkDevice`, [VkSemaphoreGetFdInfoKHR](VkSemaphoreGetFdInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetSemaphoreFdKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSemaphoreGetFdInfoKHR](VkSemaphoreGetFdInfoKHR.md).
