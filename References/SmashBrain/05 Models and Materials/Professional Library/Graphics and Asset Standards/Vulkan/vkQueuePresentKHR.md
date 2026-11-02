---
title: "vkQueuePresentKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkQueuePresentKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkQueuePresentKHR - Queue an image for presentation

## C Specification

After queueing all rendering commands and transitioning the image to the
correct layout, to queue an image for presentation, call:

```c
VkResult vkQueuePresentKHR(
    VkQueue                                     queue,
    const VkPresentInfoKHR*                     pPresentInfo);
```

## Parameters

  * `queue` is a queue that is capable of presentation to the target
    surface's platform on the same device as the image's swapchain.
  * `pPresentInfo` is a pointer to a [VkPresentInfoKHR](VkPresentInfoKHR.md) structure
    specifying parameters of the presentation.

## Description

**NOTE**
There is no requirement for an application to present images in the same
order that they were acquired - applications can arbitrarily present any
image that is currently acquired.

**NOTE**
The origin of the native orientation of the surface coordinate system is not
specified in the Vulkan specification; it depends on the platform.
For most platforms the origin is by default upper-left, meaning the pixel of
the presented `VkImage` at coordinates $(0,0)$ would appear at the
upper left pixel of the platform surface (assuming
`VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and the display standing the
right way up).

The result codes `VK_ERROR_OUT_OF_DATE_KHR` and `VK_SUBOPTIMAL_KHR`
have the same meaning when returned by `vkQueuePresentKHR` as they do
when returned by [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md).
If any `swapchain` member of `pPresentInfo` was created with
`VK_FULL_SCREEN_EXCLUSIVE_APPLICATION_CONTROLLED_EXT`,
`VK_ERROR_FULL_SCREEN_EXCLUSIVE_MODE_LOST_EXT` will be returned if that
swapchain does not have exclusive full-screen access, possibly for
implementation-specific reasons outside of the application's control.
If multiple swapchains are presented, the result code is determined by
applying the following rules in order:

  * If the device is lost, `VK_ERROR_DEVICE_LOST` is returned.
  * If any of the target surfaces are no longer available the error
    `VK_ERROR_SURFACE_LOST_KHR` is returned.
  * If any of the presents would have a result of
    `VK_ERROR_OUT_OF_DATE_KHR` if issued separately then
    `VK_ERROR_OUT_OF_DATE_KHR` is returned.
  * If any of the presents would have a result of
    `VK_ERROR_PRESENT_TIMING_QUEUE_FULL_EXT` if issued separately then
    `VK_ERROR_PRESENT_TIMING_QUEUE_FULL_EXT` is returned.
  * If any of the presents would have a result of
    `VK_ERROR_FULL_SCREEN_EXCLUSIVE_MODE_LOST_EXT` if issued separately
    then `VK_ERROR_FULL_SCREEN_EXCLUSIVE_MODE_LOST_EXT` is returned.
  * If any of the presents would have a result of `VK_SUBOPTIMAL_KHR` if
    issued separately then `VK_SUBOPTIMAL_KHR` is returned.
  * Otherwise `VK_SUCCESS` is returned.

Any writes to memory backing the images referenced by the
`pImageIndices` and `pSwapchains` members of `pPresentInfo`,
that are available before `vkQueuePresentKHR` is executed, are
automatically made visible to the read access performed by the presentation
engine.
This automatic visibility operation for an image happens-after the semaphore
wait operation, and happens-before the presentation engine accesses the
image.

Presentation is a read-only operation that will not affect the content of
the presentable images.
Upon reacquiring the image and transitioning it away from the
`VK_IMAGE_LAYOUT_PRESENT_SRC_KHR` layout, the contents will be the same
as they were prior to transitioning the image to the present source layout
and presenting it.
However, if a mechanism other than Vulkan is used to modify the platform
window associated with the swapchain, the content of all presentable images
in the swapchain becomes undefined:.

Calls to `vkQueuePresentKHR` may block, but must return in finite
time.
The processing of the presentation happens in issue order with other queue
operations, but semaphores must be used to ensure that prior rendering and
other commands in the specified queue complete before the presentation
begins.
The presentation command itself does not delay processing of subsequent
commands on the queue.
However, presentation requests sent to a particular queue are always
performed in order.
Exact presentation timing is controlled by the semantics of the presentation
engine and native platform in use.

If an image is presented to a swapchain created from a display surface, the
mode of the associated display will be updated, if necessary, to match the
mode specified when creating the display surface.
The mode switch and presentation of the specified image will be performed as
one atomic operation.

Queueing an image for presentation defines a set of _queue operations_,
including waiting on the semaphores and submitting a presentation request to
the presentation engine.
However, the scope of this set of queue operations does not include the
actual processing of the image by the presentation engine.

If `vkQueuePresentKHR` fails to enqueue the corresponding set of queue
operations, it may return `VK_ERROR_OUT_OF_HOST_MEMORY` or
`VK_ERROR_OUT_OF_DEVICE_MEMORY`.
If it does, the implementation must ensure that the state and contents of
any resources or synchronization primitives referenced are unaffected by the
call or its failure.

If `vkQueuePresentKHR` fails in such a way that the implementation is
unable to make that guarantee, the implementation must return
`VK_ERROR_DEVICE_LOST`.

However, if the presentation request is rejected by the presentation engine
with an error `VK_ERROR_OUT_OF_DATE_KHR`,
`VK_ERROR_FULL_SCREEN_EXCLUSIVE_MODE_LOST_EXT`,
`VK_ERROR_PRESENT_TIMING_QUEUE_FULL_EXT`,
or `VK_ERROR_SURFACE_LOST_KHR`, the set of queue operations is still
considered to be enqueued and thus any [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting) specified in [VkPresentInfoKHR](VkPresentInfoKHR.md) will execute
when the corresponding queue operation is complete.

`vkQueuePresentKHR` releases the acquisition of the images referenced by
`pImageIndices`.
The queue family corresponding to the queue `vkQueuePresentKHR` is
executed on must have ownership of the presented images as defined in
[Resource Sharing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-sharing).
`vkQueuePresentKHR` does not alter the queue family ownership, but the
presented images must not be used again before they have been reacquired
using [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md).

**NOTE**
The application can continue to present any acquired images from a retired
swapchain as long as the swapchain has not entered a state that causes
`vkQueuePresentKHR` to return `VK_ERROR_OUT_OF_DATE_KHR`.

### Valid Usage
  * 
    Each element of `pSwapchains` member of `pPresentInfo` must be
    a swapchain that is created for a surface for which presentation is
    supported from `queue` as determined using a call to
    `vkGetPhysicalDeviceSurfaceSupportKHR`
  * 
    If more than one member of `pSwapchains` was created from a display
    surface, all display surfaces referenced that refer to the same display
    must use the same display mode
  * 
    If more than one member of `pSwapchains` was created from a display
    surface, all display surfaces referenced that refer to the same display
    must use the same [`stereoType`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#wsi-displaySurfaceStereoType)
  * 
    When a semaphore wait operation referring to a binary semaphore defined
    by the elements of the `pWaitSemaphores` member of
    `pPresentInfo` executes on `queue`, there must be no other
    queues waiting on the same semaphore
  * 
    All elements of the `pWaitSemaphores` member of `pPresentInfo`
    must be created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_BINARY`
  * 
    All elements of the `pWaitSemaphores` member of `pPresentInfo`
    must reference a semaphore signal operation that has been submitted for
    execution and any [semaphore
    signal operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) on which it depends must have also been submitted
    for execution

### Valid Usage (Implicit)
*  `queue` must be a valid `VkQueue` handle
*  `pPresentInfo` must be a valid pointer to a valid [VkPresentInfoKHR](VkPresentInfoKHR.md) structure

### {externsynctitle}
* {externsyncprefix} `queue` must be externally synchronized
    if it was not created with
    `VK_DEVICE_QUEUE_CREATE_INTERNALLY_SYNCHRONIZED_BIT_KHR`

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|-|-|-|Any|-
```

### Return Codes
Success::
* `VK_SUBOPTIMAL_KHR`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_FULL_SCREEN_EXCLUSIVE_MODE_LOST_EXT`
* `VK_ERROR_OUT_OF_DATE_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_PRESENT_TIMING_QUEUE_FULL_EXT`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_swapchain, [VkPresentInfoKHR](VkPresentInfoKHR.md), `VkQueue`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkQueuePresentKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkResult](VkResult.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md).
