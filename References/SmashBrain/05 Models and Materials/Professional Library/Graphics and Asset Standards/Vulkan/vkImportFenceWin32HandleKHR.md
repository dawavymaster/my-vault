---
title: "vkImportFenceWin32HandleKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkImportFenceWin32HandleKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkImportFenceWin32HandleKHR - Import a fence from a Windows HANDLE

## C Specification

To import a fence payload from a Windows handle, call:

```c
VkResult vkImportFenceWin32HandleKHR(
    VkDevice                                    device,
    const VkImportFenceWin32HandleInfoKHR*      pImportFenceWin32HandleInfo);
```

## Parameters

  * `device` is the logical device that created the fence.
  * `pImportFenceWin32HandleInfo` is a pointer to a
    [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md) structure specifying the fence and
    import parameters.

## Description

Importing a fence payload from Windows handles does not transfer ownership
of the handle to the Vulkan implementation.
For handle types defined as NT handles, the application must release
ownership using the `CloseHandle` system call when the handle is no
longer needed.

Applications can import the same fence payload into multiple instances of
Vulkan, into the same instance from which it was exported, and multiple
times into a given Vulkan instance.

### Valid Usage
  * 
    `fence` must not be associated with any queue command that has not
    yet completed execution on that queue

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pImportFenceWin32HandleInfo` must be a valid pointer to a valid [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_EXTERNAL_HANDLE`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_external_fence_win32, `VkDevice`, [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkImportFenceWin32HandleKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md), [VkResult](VkResult.md).
