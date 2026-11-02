---
title: "VkSemaphoreGetFdInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkSemaphoreGetFdInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSemaphoreGetFdInfoKHR - Structure describing a POSIX FD semaphore export operation

## C Specification

The `VkSemaphoreGetFdInfoKHR` structure is defined as:

```c
typedef struct VkSemaphoreGetFdInfoKHR {
    VkStructureType                          sType;
    const void*                              pNext;
    VkSemaphore                              semaphore;
    VkExternalSemaphoreHandleTypeFlagBits    handleType;
} VkSemaphoreGetFdInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `semaphore` is the semaphore from which state will be exported.
  * `handleType` is a [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) value
    specifying the type of handle requested.

## Description

The properties of the file descriptor returned depend on the value of
`handleType`.
See [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) for a description of the
properties of the defined external semaphore handle types.

### Valid Usage
  * 
    `handleType` must have been included in
    [VkExportSemaphoreCreateInfo](VkExportSemaphoreCreateInfo.md)::`handleTypes` when
    `semaphore`'s current payload was created
  * 
    `semaphore` must not currently have its payload replaced by an
    imported payload as described below in
    [Importing Semaphore Payloads](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-importing)
    unless that imported payload's handle type was included in
    [VkExternalSemaphoreProperties](VkExternalSemaphoreProperties.md)::`exportFromImportedHandleTypes`
    for `handleType`
  * 
    If `handleType` refers to a handle type with copy payload
    transference semantics, as defined below in
    [Importing Semaphore Payloads](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-importing),
    there must be no queue waiting on `semaphore`
  * 
    If `handleType` refers to a handle type with copy payload
    transference semantics, `semaphore` must be signaled, or have an
    associated [semaphore signal
    operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) pending execution
  * 
    `handleType` must be defined as a POSIX file descriptor handle
  * 
    If `handleType` refers to a handle type with copy payload
    transference semantics, `semaphore` must have been created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_BINARY`
  * 
    If `handleType` refers to a handle type with copy payload
    transference semantics, `semaphore` must have an associated
    semaphore signal operation that has been submitted for execution and any
    semaphore signal operations on which it depends must have also been
    submitted for execution

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SEMAPHORE_GET_FD_INFO_KHR`
*  `pNext` must be `NULL`
*  `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  `handleType` must be a valid [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) value

## See Also

reflink:VK_KHR_external_semaphore_fd, [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [vkGetSemaphoreFdKHR](vkGetSemaphoreFdKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSemaphoreGetFdInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportSemaphoreCreateInfo](VkExportSemaphoreCreateInfo.md), [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkExternalSemaphoreProperties](VkExternalSemaphoreProperties.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [vkGetSemaphoreFdKHR](vkGetSemaphoreFdKHR.md).
