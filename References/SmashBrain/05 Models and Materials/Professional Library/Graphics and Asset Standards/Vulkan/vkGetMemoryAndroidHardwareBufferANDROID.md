---
title: "vkGetMemoryAndroidHardwareBufferANDROID"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkGetMemoryAndroidHardwareBufferANDROID

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetMemoryAndroidHardwareBufferANDROID - Get an Android hardware buffer for a memory object

## C Specification

To export an Android hardware buffer referencing the payload of a Vulkan
device memory object, call:

```c
VkResult vkGetMemoryAndroidHardwareBufferANDROID(
    VkDevice                                    device,
    const VkMemoryGetAndroidHardwareBufferInfoANDROID* pInfo,
    struct AHardwareBuffer**                    pBuffer);
```

## Parameters

  * `device` is the logical device that created the device memory being
    exported.
  * `pInfo` is a pointer to a
    `VkMemoryGetAndroidHardwareBufferInfoANDROID` structure containing
    parameters of the export operation.
  * `pBuffer` will return an Android hardware buffer referencing the
    payload of the device memory object.

## Description

Each call to `vkGetMemoryAndroidHardwareBufferANDROID` must return an
Android hardware buffer with a new reference acquired in addition to the
reference held by the `VkDeviceMemory`.
To avoid leaking resources, the application must release the reference by
calling `AHardwareBuffer_release` when it is no longer needed.
When called with the same handle in
`VkMemoryGetAndroidHardwareBufferInfoANDROID`::`memory`,
`vkGetMemoryAndroidHardwareBufferANDROID` must return the same Android
hardware buffer object.
If the device memory was created by importing an Android hardware buffer,
`vkGetMemoryAndroidHardwareBufferANDROID` must return that same Android
hardware buffer object.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid `VkMemoryGetAndroidHardwareBufferInfoANDROID` structure
*  `pBuffer` must be a valid pointer to a valid pointer to an `AHardwareBuffer` value

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ANDROID_external_memory_android_hardware_buffer, `VkDevice`, `VkMemoryGetAndroidHardwareBufferInfoANDROID`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetMemoryAndroidHardwareBufferANDROID).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).
