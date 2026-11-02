---
title: "VkImportAndroidHardwareBufferInfoANDROID"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkImportAndroidHardwareBufferInfoANDROID

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportAndroidHardwareBufferInfoANDROID - Import memory from an Android hardware buffer

## C Specification

To import memory created outside of the current Vulkan instance from an
Android hardware buffer, add a
`VkImportAndroidHardwareBufferInfoANDROID` structure to the `pNext`
chain of the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure.
The `VkImportAndroidHardwareBufferInfoANDROID` structure is defined as:

```c
typedef struct VkImportAndroidHardwareBufferInfoANDROID {
    VkStructureType            sType;
    const void*                pNext;
    struct AHardwareBuffer*    buffer;
} VkImportAndroidHardwareBufferInfoANDROID;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `buffer` is the Android hardware buffer to import.

## Description

If the [vkAllocateMemory](vkAllocateMemory.md) command succeeds, the implementation must
acquire a reference to the imported hardware buffer, which it must release
when the device memory object is freed.
If the command fails, the implementation must not retain a reference.

### Valid Usage
  * 
    If `buffer` is not `NULL`, Android hardware buffers must be
    supported for import, as reported by
`VkExternalTensorPropertiesARM`,
    `VkExternalImageFormatProperties`, or
    `VkExternalBufferProperties`
  * 
    If `buffer` is not `NULL`, it must be a valid Android hardware
    buffer object with `AHardwareBuffer_Desc`::`usage` compatible with
    Vulkan as described in [Android
    Hardware Buffers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_ANDROID_HARDWARE_BUFFER_INFO_ANDROID`
*  `buffer` must be a valid pointer to an `AHardwareBuffer` value

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_ANDROID_external_memory_android_hardware_buffer, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportAndroidHardwareBufferInfoANDROID).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md), [vkAllocateMemory](vkAllocateMemory.md).
