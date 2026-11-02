---
title: "VkFenceGetFdInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkFenceGetFdInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFenceGetFdInfoKHR - Structure describing a POSIX FD fence export operation

## C Specification

The `VkFenceGetFdInfoKHR` structure is defined as:

```c
typedef struct VkFenceGetFdInfoKHR {
    VkStructureType                      sType;
    const void*                          pNext;
    VkFence                              fence;
    VkExternalFenceHandleTypeFlagBits    handleType;
} VkFenceGetFdInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `fence` is the fence from which state will be exported.
  * `handleType` is a [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md) value
    specifying the type of handle requested.

## Description

The properties of the file descriptor returned depend on the value of
`handleType`.
See [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md) for a description of the
properties of the defined external fence handle types.

### Valid Usage
  * 
    `handleType` must have been included in
    [VkExportFenceCreateInfo](VkExportFenceCreateInfo.md)::`handleTypes` when `fence`'s
    current payload was created
  * 
    If `handleType` refers to a handle type with copy payload
    transference semantics, `fence` must be signaled, or have an
    associated [fence signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-fences-signaling)
    pending execution
  * 
    `fence` must not currently have its payload replaced by an imported
    payload as described below in
    [Importing Fence Payloads](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-fences-importing) unless
    that imported payload's handle type was included in
    `VkExternalFenceProperties`::`exportFromImportedHandleTypes` for
    `handleType`
  * 
    `handleType` must be defined as a POSIX file descriptor handle

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_FENCE_GET_FD_INFO_KHR`
*  `pNext` must be `NULL`
*  `fence` must be a valid [VkFence](VkFence.md) handle
*  `handleType` must be a valid [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md) value

## See Also

reflink:VK_KHR_external_fence_fd, [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md), [VkFence](VkFence.md), [VkStructureType](VkStructureType.md), [vkGetFenceFdKHR](vkGetFenceFdKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFenceGetFdInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportFenceCreateInfo](VkExportFenceCreateInfo.md), [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md), [VkFence](VkFence.md), [VkStructureType](VkStructureType.md), [vkGetFenceFdKHR](vkGetFenceFdKHR.md).
