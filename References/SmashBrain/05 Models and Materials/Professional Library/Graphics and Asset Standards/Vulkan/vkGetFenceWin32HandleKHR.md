---
title: "vkGetFenceWin32HandleKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkGetFenceWin32HandleKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetFenceWin32HandleKHR - Get a Windows HANDLE for a fence

## C Specification

To export a Windows handle representing the state of a fence, call:

```c
VkResult vkGetFenceWin32HandleKHR(
    VkDevice                                    device,
    const VkFenceGetWin32HandleInfoKHR*         pGetWin32HandleInfo,
    HANDLE*                                     pHandle);
```

## Parameters

  * `device` is the logical device that created the fence being
    exported.
  * `pGetWin32HandleInfo` is a pointer to a
    [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md) structure containing parameters of
    the export operation.
  * `pHandle` will return the Windows handle representing the fence
    state.

## Description

For handle types defined as NT handles, the handles returned by
`vkGetFenceWin32HandleKHR` are owned by the application.
To avoid leaking resources, the application must release ownership of them
using the `CloseHandle` system call when they are no longer needed.

Exporting a Windows handle from a fence may have side effects depending on
the transference of the specified handle type, as described in
[Importing Fence Payloads](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-fences-importing).

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pGetWin32HandleInfo` must be a valid pointer to a valid [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md) structure
*  `pHandle` must be a valid pointer to a `HANDLE` value

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_external_fence_win32, `VkDevice`, [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetFenceWin32HandleKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md), [VkResult](VkResult.md).
