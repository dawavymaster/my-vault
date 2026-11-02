---
title: "VkSemaphore"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkSemaphore

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSemaphore - Opaque handle to a semaphore object

## C Specification

Semaphores are a synchronization primitive that can be used to insert a
dependency
between queue operations or between a queue operation and the host.
[Binary semaphores](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary) have two states - signaled and unsignaled.
[Timeline semaphores](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary) have a strictly increasing 64-bit unsigned
integer payload and are signaled with respect to a particular reference
value.
A semaphore can be signaled after execution of a queue operation is
completed, and a queue operation can wait for a semaphore to become
signaled before it begins execution.
A timeline semaphore can additionally be signaled from the host with the
[vkSignalSemaphore](vkSignalSemaphore.md) command and waited on from the host with the
[vkWaitSemaphores](vkWaitSemaphores.md) command.

The internal data of a semaphore may include a reference to any resources
and pending work associated with signal or unsignal operations performed on
that semaphore object, collectively referred to as the semaphore's
_payload_.
Mechanisms to import and export that internal data to and from semaphores
are provided link:VkExportSemaphoreCreateInfo.html[below^].
These mechanisms indirectly enable applications to share semaphore state
between two or more semaphores and other synchronization primitives across
process and API boundaries.

Semaphores are represented by `VkSemaphore` handles:

```c
VK_DEFINE_NON_DISPATCHABLE_HANDLE(VkSemaphore)

```

## See Also

dlink:VK_DEFINE_NON_DISPATCHABLE_HANDLE, reflink:VK_VERSION_1_0, [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkBindSparseInfo](VkBindSparseInfo.md), [VkExportMetalSharedEventInfoEXT](VkExportMetalSharedEventInfoEXT.md), [VkImportSemaphoreFdInfoKHR](VkImportSemaphoreFdInfoKHR.md), [VkImportSemaphoreWin32HandleInfoKHR](VkImportSemaphoreWin32HandleInfoKHR.md), [VkImportSemaphoreZirconHandleInfoFUCHSIA](VkImportSemaphoreZirconHandleInfoFUCHSIA.md), `VkLatencySleepInfoNV`, [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkSemaphoreGetFdInfoKHR](VkSemaphoreGetFdInfoKHR.md), [VkSemaphoreGetWin32HandleInfoKHR](VkSemaphoreGetWin32HandleInfoKHR.md), [VkSemaphoreGetZirconHandleInfoFUCHSIA](VkSemaphoreGetZirconHandleInfoFUCHSIA.md), `VkSemaphoreSignalInfo`, [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md), [VkSemaphoreWaitInfo](VkSemaphoreWaitInfo.md), [VkSubmitInfo](VkSubmitInfo.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), [vkCreateSemaphore](vkCreateSemaphore.md), [vkDestroySemaphore](vkDestroySemaphore.md), [vkGetSemaphoreCounterValue](vkGetSemaphoreCounterValue.md), [vkGetSemaphoreCounterValue](vkGetSemaphoreCounterValue.md), `vkLatencySleepLegacyNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSemaphore).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkBindSparseInfo](VkBindSparseInfo.md), [VkExportMetalSharedEventInfoEXT](VkExportMetalSharedEventInfoEXT.md), [VkExportSemaphoreCreateInfo](VkExportSemaphoreCreateInfo.md), [VkImportSemaphoreFdInfoKHR](VkImportSemaphoreFdInfoKHR.md), [VkImportSemaphoreWin32HandleInfoKHR](VkImportSemaphoreWin32HandleInfoKHR.md), [VkImportSemaphoreZirconHandleInfoFUCHSIA](VkImportSemaphoreZirconHandleInfoFUCHSIA.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkSemaphoreGetFdInfoKHR](VkSemaphoreGetFdInfoKHR.md), [VkSemaphoreGetWin32HandleInfoKHR](VkSemaphoreGetWin32HandleInfoKHR.md), [VkSemaphoreGetZirconHandleInfoFUCHSIA](VkSemaphoreGetZirconHandleInfoFUCHSIA.md), [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md), [VkSemaphoreWaitInfo](VkSemaphoreWaitInfo.md), [VkSubmitInfo](VkSubmitInfo.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), [vkCreateSemaphore](vkCreateSemaphore.md), [vkDestroySemaphore](vkDestroySemaphore.md), [vkGetSemaphoreCounterValue](vkGetSemaphoreCounterValue.md), [vkSignalSemaphore](vkSignalSemaphore.md), [vkWaitSemaphores](vkWaitSemaphores.md).
