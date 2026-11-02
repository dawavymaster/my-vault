---
title: "vkGetMemoryWin32HandleNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkGetMemoryWin32HandleNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetMemoryWin32HandleNV - Retrieve Win32 handle to a device memory object

## C Specification

To retrieve the handle corresponding to a device memory object created with
`VkExportMemoryAllocateInfoNV`::`handleTypes` set to include
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_WIN32_BIT_NV` or
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT_NV`, call:

```c
VkResult vkGetMemoryWin32HandleNV(
    VkDevice                                    device,
    VkDeviceMemory                              memory,
    VkExternalMemoryHandleTypeFlagsNV           handleType,
    HANDLE*                                     pHandle);
```

## Parameters

  * `device` is the logical device that owns the memory.
  * `memory` is the `VkDeviceMemory` object.
  * `handleType` is a bitmask of
    `VkExternalMemoryHandleTypeFlagBitsNV` containing a single bit
    specifying the type of handle requested.
  * `pHandle` is a pointer to a Windows `HANDLE` in which the handle
    is returned.

## Description

### Valid Usage
  * 
    `handleType` must be a flag specified in
    `VkExportMemoryAllocateInfoNV`::`handleTypes` when allocating
    `memory`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `memory` must be a valid `VkDeviceMemory` handle
*  `handleType` must be a valid combination of `VkExternalMemoryHandleTypeFlagBitsNV` values
*  `pHandle` must be a valid pointer to a `HANDLE` value
*  `memory` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_external_memory_win32, `VkDevice`, `VkDeviceMemory`, tlink:VkExternalMemoryHandleTypeFlagsNV

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetMemoryWin32HandleNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
