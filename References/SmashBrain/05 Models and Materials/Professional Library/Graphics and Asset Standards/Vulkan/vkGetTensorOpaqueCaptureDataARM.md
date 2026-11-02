---
title: "vkGetTensorOpaqueCaptureDataARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetTensorOpaqueCaptureDataARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetTensorOpaqueCaptureDataARM - Get tensor opaque capture descriptor data for descriptor heap replay

## C Specification

To get the opaque capture descriptor data for tensors, call:

```c
VkResult vkGetTensorOpaqueCaptureDataARM(
    VkDevice                                    device,
    uint32_t                                    tensorCount,
    const VkTensorARM*                          pTensors,
    VkHostAddressRangeEXT*                      pDatas);
```

## Parameters

  * `device` is the logical device that gets the data.
  * `tensorCount` is the number of tensors to retrieve data from.
  * `pTensors` is a pointer to an array of `VkTensorARM` objects to
    retrieve the opaque capture data from.
  * `pDatas` is a pointer to an array of `VkHostAddressRangeEXT`
    structures defining the host address ranges where each tensor's opaque
    capture data will be written.

## Description

### Valid Usage
  * 
    The [`descriptorHeapCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeapCaptureReplay) feature must be enabled
  * 
    The `size` member of each element of `pDatas` must be equal to
    [`tensorCaptureReplayOpaqueDataSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-tensorCaptureReplayOpaqueDataSize)
  * 
    If `device` was created with multiple physical devices, then the
    [`bufferDeviceAddressMultiDevice`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressMultiDevice) feature must be enabled
  * 
    Each element of `pTensors` must have been created with
    `VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM` set in
    [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md)::`flags`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pTensors` must be a valid pointer to an array of `tensorCount` valid `VkTensorARM` handles
*  `pDatas` must be a valid pointer to an array of `tensorCount` `VkHostAddressRangeEXT` structures
*  `tensorCount` must be greater than `0`
*  Each element of `pTensors` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ARM_tensors, reflink:VK_EXT_descriptor_heap, `VkDevice`, `VkHostAddressRangeEXT`, `VkTensorARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetTensorOpaqueCaptureDataARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md).
