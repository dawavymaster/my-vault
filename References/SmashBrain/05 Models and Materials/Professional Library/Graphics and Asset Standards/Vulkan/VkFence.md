---
title: "VkFence"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkFence

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFence - Opaque handle to a fence object

## C Specification

Fences are a synchronization primitive that can be used to insert a
dependency from a queue to the host.
Fences have two states - signaled and unsignaled.
A fence can be signaled as part of the execution of a
[queue submission](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission) command.
Fences can be unsignaled on the host with [vkResetFences](vkResetFences.md).
Fences can be waited on by the host with the [vkWaitForFences](vkWaitForFences.md) command,
and the current state can be queried with [vkGetFenceStatus](vkGetFenceStatus.md).

The internal data of a fence may include a reference to any resources and
pending work associated with signal or unsignal operations performed on that
fence object, collectively referred to as the fence's _payload_.
Mechanisms to import and export that internal data to and from fences are
provided link:VkExportFenceCreateInfo.html[below^].
These mechanisms indirectly enable applications to share fence state between
two or more fences and other synchronization primitives across process and
API boundaries.

Fences are represented by `VkFence` handles:

```c
VK_DEFINE_NON_DISPATCHABLE_HANDLE(VkFence)

```

## See Also

dlink:VK_DEFINE_NON_DISPATCHABLE_HANDLE, reflink:VK_VERSION_1_0, [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkFenceGetFdInfoKHR](VkFenceGetFdInfoKHR.md), [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md), [VkImportFenceFdInfoKHR](VkImportFenceFdInfoKHR.md), [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md), [VkSwapchainPresentFenceInfoKHR](VkSwapchainPresentFenceInfoKHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), `vkCreateFence`, `vkDestroyFence`, [vkGetFenceStatus](vkGetFenceStatus.md), [vkQueueBindSparse](vkQueueBindSparse.md), [vkQueueSubmit](vkQueueSubmit.md), [vkQueueSubmit2](vkQueueSubmit2.md), [vkQueueSubmit2](vkQueueSubmit2.md), [vkRegisterDeviceEventEXT](vkRegisterDeviceEventEXT.md), [vkRegisterDisplayEventEXT](vkRegisterDisplayEventEXT.md), [vkResetFences](vkResetFences.md), [vkWaitForFences](vkWaitForFences.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFence).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkExportFenceCreateInfo](VkExportFenceCreateInfo.md), [VkFenceGetFdInfoKHR](VkFenceGetFdInfoKHR.md), [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md), [VkImportFenceFdInfoKHR](VkImportFenceFdInfoKHR.md), [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md), [VkSwapchainPresentFenceInfoKHR](VkSwapchainPresentFenceInfoKHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), [vkGetFenceStatus](vkGetFenceStatus.md), [vkQueueBindSparse](vkQueueBindSparse.md), [vkQueueSubmit](vkQueueSubmit.md), [vkQueueSubmit2](vkQueueSubmit2.md), [vkRegisterDeviceEventEXT](vkRegisterDeviceEventEXT.md), [vkRegisterDisplayEventEXT](vkRegisterDisplayEventEXT.md), [vkResetFences](vkResetFences.md), [vkWaitForFences](vkWaitForFences.md).
