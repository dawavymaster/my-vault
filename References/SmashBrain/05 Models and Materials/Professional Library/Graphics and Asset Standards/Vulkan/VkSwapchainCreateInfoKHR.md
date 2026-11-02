---
title: "VkSwapchainCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSwapchainCreateInfoKHR - Structure specifying parameters of a newly created swapchain object

## C Specification

The `VkSwapchainCreateInfoKHR` structure is defined as:

```c
typedef struct VkSwapchainCreateInfoKHR {
    VkStructureType                  sType;
    const void*                      pNext;
    VkSwapchainCreateFlagsKHR        flags;
    VkSurfaceKHR                     surface;
    uint32_t                         minImageCount;
    VkFormat                         imageFormat;
    VkColorSpaceKHR                  imageColorSpace;
    VkExtent2D                       imageExtent;
    uint32_t                         imageArrayLayers;
    VkImageUsageFlags                imageUsage;
    VkSharingMode                    imageSharingMode;
    uint32_t                         queueFamilyIndexCount;
    const uint32_t*                  pQueueFamilyIndices;
    VkSurfaceTransformFlagBitsKHR    preTransform;
    VkCompositeAlphaFlagBitsKHR      compositeAlpha;
    VkPresentModeKHR                 presentMode;
    VkBool32                         clipped;
    VkSwapchainKHR                   oldSwapchain;
} VkSwapchainCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkSwapchainCreateFlagBitsKHR](VkSwapchainCreateFlagBitsKHR.md)
    indicating parameters of the swapchain creation.
  * `surface` is the surface onto which the swapchain will present
    images.
    If the creation succeeds, the swapchain becomes associated with
    `surface`.
  * `minImageCount` is the minimum number of presentable images that the
    application needs.
    The implementation will either create the swapchain with at least that
    many images, or it will fail to create the swapchain.
  * `imageFormat` is a [VkFormat](VkFormat.md) value specifying the format the
    swapchain image(s) will be created with.
  * `imageColorSpace` is a [VkColorSpaceKHR](VkColorSpaceKHR.md) value specifying the
    way the swapchain interprets image data.
  * `imageExtent` is the size (in pixels) of the swapchain image(s).
    The behavior is platform-dependent if the image extent does not match
    the surface's `currentExtent` as returned by
    [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md).
**NOTE**
On some platforms, it is normal that `maxImageExtent` may become `(0,
0)`, for example when the window is minimized.
In such a case, it is not possible to create a swapchain due to the Valid
Usage requirements
, unless scaling is selected through
[VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md), if supported
.
  * `imageArrayLayers` is the number of views in a multiview/stereo
    surface.
    For non-stereoscopic-3D applications, this value is 1.
  * `imageUsage` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) describing
    the intended usage of the (acquired) swapchain images.
  * `imageSharingMode` is the sharing mode used for the image(s) of the
    swapchain.
  * `queueFamilyIndexCount` is the number of queue families having
    access to the image(s) of the swapchain when `imageSharingMode` is
    `VK_SHARING_MODE_CONCURRENT`.
  * `pQueueFamilyIndices` is a pointer to an array of queue family
    indices having access to the image(s) of the swapchain when
    `imageSharingMode` is `VK_SHARING_MODE_CONCURRENT`.
  * `preTransform` is a [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
    describing the transform, relative to the presentation engine's natural
    orientation, applied to the image content prior to presentation.
    If it does not match the `currentTransform` value returned by
    [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md), the presentation engine
    will transform the image content as part of the presentation operation.
  * `compositeAlpha` is a [VkCompositeAlphaFlagBitsKHR](VkCompositeAlphaFlagBitsKHR.md) value
    indicating the alpha compositing mode to use when this surface is
    composited together with other surfaces on certain window systems.
  * `presentMode` is the presentation mode the swapchain will use.
    A swapchain's present mode determines how incoming present requests will
    be processed and queued internally.
  * `clipped` specifies whether the Vulkan implementation is allowed to
    discard rendering operations that affect regions of the surface that are
    not visible.
    * If `clipped` is `VK_TRUE`, the presentable images associated
     with the swapchain may not own all of their pixels.
     Pixels in the presentable images that correspond to regions of the
     target surface obscured by another window on the desktop, or subject to
     some other clipping mechanism will have undefined: content when read
     back.
     Fragment shaders may not execute for these pixels, and thus any side
     effects they would have had will not occur.
     Setting `VK_TRUE` does not guarantee any clipping will occur, but
     allows more efficient presentation methods to be used on some
     platforms.
    * If `clipped` is `VK_FALSE`, presentable images associated with
     the swapchain will own all of the pixels they contain.
**NOTE**
Applications should set this value to `VK_TRUE` if they do not expect
to read back the content of presentable images before presenting them or
after reacquiring them, and if their fragment shaders do not have any side
effects that require them to run for all pixels in the presentable image.
  * `oldSwapchain` is dlink:VK_NULL_HANDLE, or the existing non-retired
    swapchain currently associated with `surface`.
    Providing a valid `oldSwapchain` may aid in the resource reuse, and
    also allows the application to still present any images that are already
    acquired from it.

## Description

Upon calling [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md) with an `oldSwapchain` that is
not dlink:VK_NULL_HANDLE, `oldSwapchain` is retired -- even if creation
of the new swapchain fails.
The new swapchain is created in the non-retired state whether or not
`oldSwapchain` is dlink:VK_NULL_HANDLE.

Upon calling [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md) with an `oldSwapchain` that is
not dlink:VK_NULL_HANDLE, any images from `oldSwapchain` that are not
acquired by the application may be freed by the implementation, which may
occur even if creation of the new swapchain fails.
The application can destroy `oldSwapchain` to free all memory
associated with `oldSwapchain`.

**NOTE**
Multiple retired swapchains can be associated with the same
`VkSurfaceKHR` through multiple uses of `oldSwapchain` that
outnumber calls to [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md).

After `oldSwapchain` is retired, the application can pass to
[vkQueuePresentKHR](vkQueuePresentKHR.md) any images it had already acquired from
`oldSwapchain`.
E.g., an application may present an image from the old swapchain before an
image from the new swapchain is ready to be presented.
As usual, [vkQueuePresentKHR](vkQueuePresentKHR.md) may fail if `oldSwapchain` has
entered a state that causes `VK_ERROR_OUT_OF_DATE_KHR` to be returned.

The application can continue to use a shared presentable image obtained
from `oldSwapchain` until a presentable image is acquired from the new
swapchain, as long as it has not entered a state that causes it to return
`VK_ERROR_OUT_OF_DATE_KHR`.

`imageUsage` defines the [effective usage
flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-effective-flags) for the swapchain image(s).
If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, `imageUsage` is ignored, and the effective usage flags are
defined by [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`usage`.

### Valid Usage
  * 
    `surface` must be a surface that is supported by the device as
    determined using `vkGetPhysicalDeviceSurfaceSupportKHR`
  * 
    `minImageCount` must be less than or equal to the value returned in
    the `maxImageCount` member of the [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)
    structure returned by [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md)
    for the surface if the returned `maxImageCount` is not zero
  * 
    If the [`swapchainMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-swapchainMaintenance1)
    feature is not enabled, then the `pNext` chain must not include a
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md) structure
  * 
    If `presentMode` is not
    `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR` nor
    `VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR`, then
    `minImageCount` must be greater than or equal to the value returned
    in the `minImageCount` member of the [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)
    structure returned by [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md)
    for the surface
  * 
    `minImageCount` must be `1` if `presentMode` is either
    `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR` or
    `VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR`
  * 
    `imageFormat` and `imageColorSpace` must match the `format`
    and `colorSpace` members, respectively, of one of the
    `VkSurfaceFormatKHR` structures returned by
    [vkGetPhysicalDeviceSurfaceFormatsKHR](vkGetPhysicalDeviceSurfaceFormatsKHR.md) for the surface
  * 
    If a [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md) structure was not
    included in the `pNext` chain, or it is included and
    [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md)::`scalingBehavior` is
    zero then
    `imageExtent` must be between `minImageExtent` and
    `maxImageExtent`, inclusive, where `minImageExtent` and
    `maxImageExtent` are members of the [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)
    structure returned by [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md)
    for the surface
  * 
    If a [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md) structure was included
    in the `pNext` chain and
    [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md)::`scalingBehavior` is
    not zero then `imageExtent` must be between
    `minScaledImageExtent` and `maxScaledImageExtent`, inclusive,
    where `minScaledImageExtent` and `maxScaledImageExtent` are
    members of the [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md) structure
    returned by [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md) for the
    surface and `presentMode`
  * 
    If the [`swapchainMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-swapchainMaintenance1)
    feature is not enabled, then `flags` must not include
    `VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_KHR`
  * 
    `imageExtent` members `width` and `height` must both be
    non-zero
  * 
    `imageArrayLayers` must be greater than `0` and less than or equal
    to the `maxImageArrayLayers` member of the
    [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md) structure returned by
    [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md) for the surface
  * 
    If `presentMode` is
    `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`,
    `VK_PRESENT_MODE_IMMEDIATE_KHR`, `VK_PRESENT_MODE_MAILBOX_KHR`,
    `VK_PRESENT_MODE_FIFO_KHR` or
    `VK_PRESENT_MODE_FIFO_RELAXED_KHR`, `imageUsage` must be a
    subset of the supported usage flags present in the
    `supportedUsageFlags` member of the [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)
    structure returned by [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md)
    for `surface`
  * 
    If `presentMode` is `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR`
    or `VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR`, `imageUsage`
    must be a subset of the supported usage flags present in the
    `sharedPresentSupportedUsageFlags` member of the
    [VkSharedPresentSurfaceCapabilitiesKHR](VkSharedPresentSurfaceCapabilitiesKHR.md) structure returned by
    [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md) for `surface`
  * 
    If `imageSharingMode` is `VK_SHARING_MODE_CONCURRENT`,
    `pQueueFamilyIndices` must be a valid pointer to an array of
    `queueFamilyIndexCount` `uint32_t` values
  * 
    If `imageSharingMode` is `VK_SHARING_MODE_CONCURRENT`,
    `queueFamilyIndexCount` must be greater than `1`
  * 
    If `imageSharingMode` is `VK_SHARING_MODE_CONCURRENT`, each
    element of `pQueueFamilyIndices` must be unique and must be less
    than `pQueueFamilyPropertyCount` returned by either
    [vkGetPhysicalDeviceQueueFamilyProperties](vkGetPhysicalDeviceQueueFamilyProperties.md)
    or [vkGetPhysicalDeviceQueueFamilyProperties2](vkGetPhysicalDeviceQueueFamilyProperties2.md)
    for the `physicalDevice` that was used to create `device`
  * 
    `preTransform` must be one of the bits present in the
    `supportedTransforms` member of the [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)
    structure returned by [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md)
    for the surface
  * 
    `compositeAlpha` must be one of the bits present in the
    `supportedCompositeAlpha` member of the
    [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md) structure returned by
    [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md) for the surface
  * 
    `presentMode` must be one of the [VkPresentModeKHR](VkPresentModeKHR.md) values
    returned by [vkGetPhysicalDeviceSurfacePresentModesKHR](vkGetPhysicalDeviceSurfacePresentModesKHR.md) for the
    surface
  * 
    If the [`presentModeFifoLatestReady`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentModeFifoLatestReady) feature is not enabled,
    `presentMode` must not be
    `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`
  * 
    If the logical device was created with
    [VkDeviceGroupDeviceCreateInfo](VkDeviceGroupDeviceCreateInfo.md)::`physicalDeviceCount` equal to
    1,
    `flags` must not contain
    `VK_SWAPCHAIN_CREATE_SPLIT_INSTANCE_BIND_REGIONS_BIT_KHR`
  * 
    If `oldSwapchain` is not dlink:VK_NULL_HANDLE, `oldSwapchain`
    must be a non-retired swapchain associated with the native window
    referred to by `surface`
  * 
    The [implied image creation
    parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#swapchain-wsi-image-create-info) of the swapchain must be supported as reported by
    [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md)
    or [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)
  * 
    If `flags` contains `VK_SWAPCHAIN_CREATE_MUTABLE_FORMAT_BIT_KHR`
    then the `pNext` chain must include a
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure with a `viewFormatCount`
    greater than zero and `pViewFormats` must have an element equal to
    `imageFormat`
  * 
    If a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure was included in the
    `pNext` chain and
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount` is not zero
    then all of the formats in
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`pViewFormats` must be
    compatible with the `format` as described in the
    [compatibility table](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility)
  * 
    If `flags` does not contain
    `VK_SWAPCHAIN_CREATE_MUTABLE_FORMAT_BIT_KHR` and the `pNext`
    chain includes a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure then
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount` must be `0` or
    `1`
  * 
    If `flags` contains `VK_SWAPCHAIN_CREATE_PROTECTED_BIT_KHR`,
    then [VkSurfaceProtectedCapabilitiesKHR](VkSurfaceProtectedCapabilitiesKHR.md)::`supportsProtected`
    must be `VK_TRUE` in the [VkSurfaceProtectedCapabilitiesKHR](VkSurfaceProtectedCapabilitiesKHR.md)
    structure returned by [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md)
    for `surface`
  * 
    If the `pNext` chain includes a
    `VkSurfaceFullScreenExclusiveInfoEXT` structure with its
    `fullScreenExclusive` member set to
    `VK_FULL_SCREEN_EXCLUSIVE_APPLICATION_CONTROLLED_EXT`, and
    `surface` was created using [vkCreateWin32SurfaceKHR](vkCreateWin32SurfaceKHR.md), a
    [VkSurfaceFullScreenExclusiveWin32InfoEXT](VkSurfaceFullScreenExclusiveWin32InfoEXT.md) structure must be
    included in the `pNext` chain
  * 
    If the [`imageCompressionControlSwapchain`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageCompressionControlSwapchain) feature is not enabled, the
    `pNext` chain must not include an
    [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md) structure
  * 
    If the [`multisampledRenderToSwapchain`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multisampledRenderToSwapchain) feature is not enabled,
    `flags` must not contain
    `VK_SWAPCHAIN_CREATE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT`
  * 
    `flags` must be a subset of flags returned in
    `VkSwapchainFlagsSurfaceCapabilitiesEXT`::`swapchainSupportedFlags`
    , given `VkSwapchainCreateInfoKHR`::`presentMode` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    If none of the [`presentTiming`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentTiming),
    [`presentAtAbsoluteTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtAbsoluteTime), or
    [`presentAtRelativeTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtRelativeTime) features
    are enabled, `flags` must not contain
    `VK_SWAPCHAIN_CREATE_PRESENT_TIMING_BIT_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_CREATE_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDeviceGroupSwapchainCreateInfoKHR](VkDeviceGroupSwapchainCreateInfoKHR.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), `VkSurfaceFullScreenExclusiveInfoEXT`, [VkSurfaceFullScreenExclusiveWin32InfoEXT](VkSurfaceFullScreenExclusiveWin32InfoEXT.md), `VkSwapchainCounterCreateInfoEXT`, [VkSwapchainDisplayNativeHdrCreateInfoAMD](VkSwapchainDisplayNativeHdrCreateInfoAMD.md), `VkSwapchainLatencyCreateInfoNV`, [VkSwapchainPresentBarrierCreateInfoNV](VkSwapchainPresentBarrierCreateInfoNV.md), [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), or [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkSwapchainCreateFlagBitsKHR](VkSwapchainCreateFlagBitsKHR.md) values
*  `surface` must be a valid `VkSurfaceKHR` handle
*  `imageFormat` must be a valid [VkFormat](VkFormat.md) value
*  `imageColorSpace` must be a valid [VkColorSpaceKHR](VkColorSpaceKHR.md) value
*  `imageUsage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  `imageSharingMode` must be a valid [VkSharingMode](VkSharingMode.md) value
*  `preTransform` must be a valid [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
*  `compositeAlpha` must be a valid [VkCompositeAlphaFlagBitsKHR](VkCompositeAlphaFlagBitsKHR.md) value
*  `presentMode` must be a valid [VkPresentModeKHR](VkPresentModeKHR.md) value
*  If `oldSwapchain` is not dlink:VK_NULL_HANDLE, `oldSwapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  Both of `oldSwapchain`, and `surface` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkInstance`

### {externsynctitle}
* {externsyncprefix} `surface` must be externally synchronized
* {externsyncprefix} `oldSwapchain` must be externally synchronized

## See Also

reflink:VK_KHR_swapchain, `VkBool32`, [VkColorSpaceKHR](VkColorSpaceKHR.md), [VkCompositeAlphaFlagBitsKHR](VkCompositeAlphaFlagBitsKHR.md), `VkExtent2D`, [VkFormat](VkFormat.md), tlink:VkImageUsageFlags, [VkPresentModeKHR](VkPresentModeKHR.md), [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), `VkSurfaceKHR`, [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), tlink:VkSwapchainCreateFlagsKHR, [VkSwapchainKHR](VkSwapchainKHR.md), [vkCreateSharedSwapchainsKHR](vkCreateSharedSwapchainsKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkColorSpaceKHR](VkColorSpaceKHR.md), [VkCompositeAlphaFlagBitsKHR](VkCompositeAlphaFlagBitsKHR.md), [VkDeviceGroupDeviceCreateInfo](VkDeviceGroupDeviceCreateInfo.md), [VkDeviceGroupSwapchainCreateInfoKHR](VkDeviceGroupSwapchainCreateInfoKHR.md), [VkFormat](VkFormat.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkSharedPresentSurfaceCapabilitiesKHR](VkSharedPresentSurfaceCapabilitiesKHR.md), [VkSharingMode](VkSharingMode.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [VkSurfaceFullScreenExclusiveWin32InfoEXT](VkSurfaceFullScreenExclusiveWin32InfoEXT.md), [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md), [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md), [VkSurfaceProtectedCapabilitiesKHR](VkSurfaceProtectedCapabilitiesKHR.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), [VkSwapchainCreateFlagBitsKHR](VkSwapchainCreateFlagBitsKHR.md), [VkSwapchainDisplayNativeHdrCreateInfoAMD](VkSwapchainDisplayNativeHdrCreateInfoAMD.md), [VkSwapchainKHR](VkSwapchainKHR.md), [VkSwapchainPresentBarrierCreateInfoNV](VkSwapchainPresentBarrierCreateInfoNV.md), [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md), [vkCreateSharedSwapchainsKHR](vkCreateSharedSwapchainsKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkCreateWin32SurfaceKHR](vkCreateWin32SurfaceKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md).
