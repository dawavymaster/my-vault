---
title: "VkDeviceGroupPresentInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkDeviceGroupPresentInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceGroupPresentInfoKHR - Mode and mask controlling which physical devices' images are presented

## C Specification

If the `pNext` chain of [VkPresentInfoKHR](VkPresentInfoKHR.md) includes a
`VkDeviceGroupPresentInfoKHR` structure, then that structure includes an
array of device masks and a device group present mode.

The `VkDeviceGroupPresentInfoKHR` structure is defined as:

```c
typedef struct VkDeviceGroupPresentInfoKHR {
    VkStructureType                        sType;
    const void*                            pNext;
    uint32_t                               swapchainCount;
    const uint32_t*                        pDeviceMasks;
    VkDeviceGroupPresentModeFlagBitsKHR    mode;
} VkDeviceGroupPresentInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is zero or the number of elements in
    `pDeviceMasks`.
  * `pDeviceMasks` is a pointer to an array of device masks, one for
    each element of [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pSwapchains`.
  * `mode` is a `VkDeviceGroupPresentModeFlagBitsKHR` value
    specifying the device group present mode that will be used for this
    present.

## Description

If `mode` is `VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_BIT_KHR`, then each
element of `pDeviceMasks` selects which instance of the swapchain image
is presented.
Each element of `pDeviceMasks` must have exactly one bit set, and the
corresponding physical device must have a presentation engine as reported
by [VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md).

If `mode` is `VK_DEVICE_GROUP_PRESENT_MODE_REMOTE_BIT_KHR`, then
each element of `pDeviceMasks` selects which instance of the swapchain
image is presented.
Each element of `pDeviceMasks` must have exactly one bit set, and some
physical device in the logical device must include that bit in its
[VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md)::`presentMask`.

If `mode` is `VK_DEVICE_GROUP_PRESENT_MODE_SUM_BIT_KHR`, then each
element of `pDeviceMasks` selects which instances of the swapchain image
are component-wise summed and the sum of those images is presented.
If the sum in any component is outside the representable range, the value of
that component is undefined:.
Each element of `pDeviceMasks` must have a value for which all set bits
are set in one of the elements of
[VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md)::`presentMask`.

If `mode` is
`VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_MULTI_DEVICE_BIT_KHR`, then each
element of `pDeviceMasks` selects which instance(s) of the swapchain
images are presented.
For each bit set in each element of `pDeviceMasks`, the corresponding
physical device must have a presentation engine as reported by
[VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md).

If `VkDeviceGroupPresentInfoKHR` is not provided or `swapchainCount`
is zero then the masks are considered to be `1`.
If `VkDeviceGroupPresentInfoKHR` is not provided, `mode` is
considered to be `VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_BIT_KHR`.

### Valid Usage
  * 
    `swapchainCount` must equal `0` or
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`
  * 
    If `mode` is `VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_BIT_KHR`, then
    each element of `pDeviceMasks` must have exactly one bit set, and
    the corresponding element of
    [VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md)::`presentMask` must be
    non-zero
  * 
    If `mode` is `VK_DEVICE_GROUP_PRESENT_MODE_REMOTE_BIT_KHR`, then
    each element of `pDeviceMasks` must have exactly one bit set, and
    some physical device in the logical device must include that bit in its
    [VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md)::`presentMask`
  * 
    If `mode` is `VK_DEVICE_GROUP_PRESENT_MODE_SUM_BIT_KHR`, then
    each element of `pDeviceMasks` must have a value for which all set
    bits are set in one of the elements of
    [VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md)::`presentMask`
  * 
    If `mode` is
    `VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_MULTI_DEVICE_BIT_KHR`, then for
    each bit set in each element of `pDeviceMasks`, the corresponding
    element of [VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md)::`presentMask`
    must be non-zero
  * 
    The value of each element of `pDeviceMasks` must be equal to the
    device mask passed in [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md)::`deviceMask`
    when the image index was last acquired
  * 
    `mode` must have exactly one bit set, and that bit must have been
    included in [VkDeviceGroupSwapchainCreateInfoKHR](VkDeviceGroupSwapchainCreateInfoKHR.md)::`modes`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_GROUP_PRESENT_INFO_KHR`
*  If `swapchainCount` is not `0`, `pDeviceMasks` must be a valid pointer to an array of `swapchainCount` `uint32_t` values
*  `mode` must be a valid `VkDeviceGroupPresentModeFlagBitsKHR` value

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_KHR_swapchain, reflink:VK_VERSION_1_1, `VkDeviceGroupPresentModeFlagBitsKHR`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceGroupPresentInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkDeviceGroupPresentCapabilitiesKHR](VkDeviceGroupPresentCapabilitiesKHR.md), [VkDeviceGroupSwapchainCreateInfoKHR](VkDeviceGroupSwapchainCreateInfoKHR.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkStructureType](VkStructureType.md).
