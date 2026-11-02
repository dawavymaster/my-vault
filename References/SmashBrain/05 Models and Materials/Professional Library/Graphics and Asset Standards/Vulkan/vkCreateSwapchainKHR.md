---
title: "vkCreateSwapchainKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkCreateSwapchainKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateSwapchainKHR - Create a swapchain

## C Specification

To create a swapchain, call:

```c
VkResult vkCreateSwapchainKHR(
    VkDevice                                    device,
    const VkSwapchainCreateInfoKHR*             pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkSwapchainKHR*                             pSwapchain);
```

## Parameters

  * `device` is the device to create the swapchain for.
  * `pCreateInfo` is a pointer to a [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)
    structure specifying the parameters of the created swapchain.
  * `pAllocator` is the allocator used for host memory allocated for the
    swapchain object when there is no more specific allocator available (see
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation)).
  * `pSwapchain` is a pointer to a [VkSwapchainKHR](VkSwapchainKHR.md) handle in which
    the created swapchain object will be returned.

## Description

As mentioned above, if `vkCreateSwapchainKHR` succeeds, it will return a
handle to a swapchain containing an array of at least
`pCreateInfo`->minImageCount presentable images.

While acquired by the application, presentable images can be used in any
way that equivalent non-presentable images can be used.
A presentable image is equivalent to a non-presentable image created with
the following [VkImageCreateInfo](VkImageCreateInfo.md) parameters:

```text
| [VkImageCreateInfo](VkImageCreateInfo.md) Field | Value
| `flags`                   |
`VK_IMAGE_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT` is set if
`VK_SWAPCHAIN_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT_KHR` is set

`VK_IMAGE_CREATE_PROTECTED_BIT` is set if
`VK_SWAPCHAIN_CREATE_PROTECTED_BIT_KHR` is set

`VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` and
`VK_IMAGE_CREATE_EXTENDED_USAGE_BIT_KHR` are both set if
`VK_SWAPCHAIN_CREATE_MUTABLE_FORMAT_BIT_KHR` is set

`VK_IMAGE_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT` is set if
`VK_SWAPCHAIN_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT` is set

all other bits are unset
| `imageType`               | `VK_IMAGE_TYPE_2D`
| `format`                  | `pCreateInfo`->imageFormat
| `extent`                  | {`pCreateInfo`->imageExtent.width, `pCreateInfo`->imageExtent.height, `1`}
| `mipLevels`               | 1
| `arrayLayers`             | `pCreateInfo`->imageArrayLayers
| `samples`                 | `VK_SAMPLE_COUNT_1_BIT`
| `tiling`                  | `VK_IMAGE_TILING_OPTIMAL`
| `usage`                   | `pCreateInfo`->imageUsage
| `sharingMode`             | `pCreateInfo`->imageSharingMode
| `queueFamilyIndexCount`   | `pCreateInfo`->queueFamilyIndexCount
| `pQueueFamilyIndices`     | `pCreateInfo`->pQueueFamilyIndices
| `initialLayout`           | `VK_IMAGE_LAYOUT_UNDEFINED`
```

The `pCreateInfo`->surface must not be destroyed until after the
swapchain is destroyed.

If `oldSwapchain` is dlink:VK_NULL_HANDLE, and
the native window referred to by `pCreateInfo`->surface is already
associated with a Vulkan swapchain, `VK_ERROR_NATIVE_WINDOW_IN_USE_KHR`
must be returned.

If `oldSwapchain` is a valid swapchain and there are outstanding calls
to [vkWaitForPresent2KHR](vkWaitForPresent2KHR.md), then `vkCreateSwapchainKHR` may block
until those calls complete.

If the native window referred to by `pCreateInfo`->surface is already
associated with a non-Vulkan graphics API surface,
`VK_ERROR_NATIVE_WINDOW_IN_USE_KHR` must be returned.

The native window referred to by `pCreateInfo`->surface must not become
associated with a non-Vulkan graphics API surface before all associated
Vulkan swapchains have been destroyed.

`vkCreateSwapchainKHR` will return `VK_ERROR_DEVICE_LOST` if the
logical device was lost.
The [VkSwapchainKHR](VkSwapchainKHR.md) is a child of the `device`, and must be
destroyed before the `device`.
However, `VkSurfaceKHR` is not a child of any `VkDevice` and is not
affected by the lost device.
After successfully recreating a `VkDevice`, the same `VkSurfaceKHR`
can be used to create a new [VkSwapchainKHR](VkSwapchainKHR.md), provided the previous one
was destroyed.

If the `oldSwapchain` parameter of `pCreateInfo` is a valid
swapchain, which has exclusive full-screen access, that access is released
from `pCreateInfo`->oldSwapchain.
If the command succeeds in this case, the newly created swapchain will
automatically acquire exclusive full-screen access from
`pCreateInfo`->oldSwapchain.

**NOTE**
This implicit transfer is intended to avoid exiting and entering full-screen
exclusive mode, which may otherwise cause unwanted visual updates to the
display.

In some cases, swapchain creation may fail if exclusive full-screen mode is
requested for application control, but for some implementation-specific
reason exclusive full-screen access is unavailable for the particular
combination of parameters provided.
If this occurs, `VK_ERROR_INITIALIZATION_FAILED` will be returned.

**NOTE**
In particular, it will fail if the `imageExtent` member of
`pCreateInfo` does not match the extents of the monitor.
Other reasons for failure may include the application not being set as
high-dpi aware, or if the physical device and monitor are not compatible in
this mode.

If the `pNext` chain of [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) includes a
[VkSwapchainPresentBarrierCreateInfoNV](VkSwapchainPresentBarrierCreateInfoNV.md) structure, then that structure
includes additional swapchain creation parameters specific to the present
barrier.
Swapchain creation may fail if the state of the current system restricts
the usage of the present barrier feature
`VkSurfaceCapabilitiesPresentBarrierNV`, or a swapchain itself does not
satisfy all the required conditions.
In this scenario `VK_ERROR_INITIALIZATION_FAILED` is returned.

When the `VkSurfaceKHR` in [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) is a display
surface, then the `VkDisplayModeKHR` in display surface's
[VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md) is associated with a particular
`VkDisplayKHR`.
Swapchain creation may fail if that `VkDisplayKHR` is not acquired by
the application.
In this scenario `VK_ERROR_INITIALIZATION_FAILED` is returned.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pSwapchain` must be a valid pointer to a [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_COMPRESSION_EXHAUSTED_EXT`
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_NATIVE_WINDOW_IN_USE_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_swapchain, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateSwapchainKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkResult](VkResult.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [VkSwapchainKHR](VkSwapchainKHR.md), [VkSwapchainPresentBarrierCreateInfoNV](VkSwapchainPresentBarrierCreateInfoNV.md), [vkWaitForPresent2KHR](vkWaitForPresent2KHR.md).
