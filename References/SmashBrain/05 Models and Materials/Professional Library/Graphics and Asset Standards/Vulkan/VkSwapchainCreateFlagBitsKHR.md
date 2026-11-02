---
title: "VkSwapchainCreateFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainCreateFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSwapchainCreateFlagBitsKHR - Bitmask controlling swapchain creation

## C Specification

Bits which can be set in [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`flags`,
specifying parameters of swapchain creation, are:

```c
typedef enum VkSwapchainCreateFlagBitsKHR {
  // Provided by VK_VERSION_1_1 with VK_KHR_swapchain, VK_KHR_device_group with VK_KHR_swapchain
    VK_SWAPCHAIN_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT_KHR = 0x00000001,
  // Provided by VK_VERSION_1_1 with VK_KHR_swapchain
    VK_SWAPCHAIN_CREATE_PROTECTED_BIT_KHR = 0x00000002,
  // Provided by VK_KHR_swapchain_mutable_format
    VK_SWAPCHAIN_CREATE_MUTABLE_FORMAT_BIT_KHR = 0x00000004,
  // Provided by VK_EXT_present_timing
    VK_SWAPCHAIN_CREATE_PRESENT_TIMING_BIT_EXT = 0x00000200,
  // Provided by VK_KHR_present_id2
    VK_SWAPCHAIN_CREATE_PRESENT_ID_2_BIT_KHR = 0x00000040,
  // Provided by VK_KHR_present_wait2
    VK_SWAPCHAIN_CREATE_PRESENT_WAIT_2_BIT_KHR = 0x00000080,
  // Provided by VK_KHR_swapchain_maintenance1
    VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_KHR = 0x00000008,
  // Provided by VK_EXT_multisampled_render_to_swapchain
    VK_SWAPCHAIN_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT = 0x00000100,
  // Provided by VK_EXT_swapchain_maintenance1
    VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_EXT = VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_KHR,
} VkSwapchainCreateFlagBitsKHR;
```

## Description

  * `VK_SWAPCHAIN_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT_KHR` specifies
    that images created from the swapchain (i.e. with the `swapchain`
    member of [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md) set to this swapchain's
    handle) must use `VK_IMAGE_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT`.
  * `VK_SWAPCHAIN_CREATE_PROTECTED_BIT_KHR` specifies that images
    created from the swapchain are protected images.
  * `VK_SWAPCHAIN_CREATE_MUTABLE_FORMAT_BIT_KHR` specifies that the
    images of the swapchain can be used to create a `VkImageView` with
    a different format than what the swapchain was created with.
    The list of allowed image view formats is specified by adding a
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure to the `pNext` chain of
    [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md).
    In addition, this flag also specifies that the swapchain can be created
    with usage flags that are not supported for the format the swapchain is
    created with but are supported for at least one of the allowed image
    view formats.
  * `VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_KHR` specifies
    that the implementation may defer allocation of memory associated with
    each swapchain image until its index is to be returned from
    [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md)
or [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md)
    for the first time.
  * `VK_SWAPCHAIN_CREATE_PRESENT_ID_2_BIT_KHR` specifies that
    applications can include the [VkPresentId2KHR](VkPresentId2KHR.md) structure in the
    `pNext` chain of the [VkPresentInfoKHR](VkPresentInfoKHR.md) structure to associate
    an identifier with each presentation request.
  * `VK_SWAPCHAIN_CREATE_PRESENT_WAIT_2_BIT_KHR` specifies that
    applications can use [vkWaitForPresent2KHR](vkWaitForPresent2KHR.md) to wait for the
    presentation engine to have begun presentation of the presentation
    request associated with `VkPresentWait2InfoKHR`::`presentId` on
    `swapchain`.
  * `VK_SWAPCHAIN_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT`
    specifies that an image can be used with
    [multisampled rendering as a
    single-sampled render pass attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#multisampled-render-to-single-sampled).
  * `VK_SWAPCHAIN_CREATE_PRESENT_TIMING_BIT_EXT` specifies that features
    supported by the swapchain device in
    [VkPhysicalDevicePresentTimingFeaturesEXT](VkPhysicalDevicePresentTimingFeaturesEXT.md) can be used to collect
    timing information or schedule presentation requests at specific times.

## See Also

reflink:VK_KHR_swapchain, tlink:VkSwapchainCreateFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainCreateFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md), [VkPhysicalDevicePresentTimingFeaturesEXT](VkPhysicalDevicePresentTimingFeaturesEXT.md), [VkPresentId2KHR](VkPresentId2KHR.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), [vkWaitForPresent2KHR](vkWaitForPresent2KHR.md).
