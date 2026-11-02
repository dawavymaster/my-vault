---
title: "vkCreateVideoSessionKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkCreateVideoSessionKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateVideoSessionKHR - Creates a video session object

## C Specification

To create a video session object, call:

```c
VkResult vkCreateVideoSessionKHR(
    VkDevice                                    device,
    const VkVideoSessionCreateInfoKHR*          pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkVideoSessionKHR*                          pVideoSession);
```

## Parameters

  * `device` is the logical device that creates the video session.
  * `pCreateInfo` is a pointer to a [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)
    structure containing parameters to be used to create the video session.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pVideoSession` is a pointer to a `VkVideoSessionKHR` handle in
    which the resulting video session object is returned.

## Description

The resulting video session object is said to be created with the video
codec operation specified in
`pCreateInfo`->pVideoProfile->videoCodecOperation.

The name and version of the codec-specific Video Std header to be used with
the video session is specified by the `VkExtensionProperties` structure
pointed to by `pCreateInfo`->pStdHeaderVersion.
If a non-existent or unsupported Video Std header version is specified in
`pCreateInfo`->pStdHeaderVersion->specVersion, then this command returns
`VK_ERROR_VIDEO_STD_VERSION_NOT_SUPPORTED_KHR`.

Video session objects are created in _uninitialized_ state.
In order to transition the video session into _initial_ state, the
application must issue a [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md) command with
`VkVideoCodingControlInfoKHR`::`flags` including
`VK_VIDEO_CODING_CONTROL_RESET_BIT_KHR`.

Video session objects also maintain the
[state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-state-and-backing-store) of the DPB.
The number of DPB slots usable with the created video session is specified
in `pCreateInfo`->maxDpbSlots, and each slot is initially in the
[inactive state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states).

Each [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) maintained by the created video session can
refer to a [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) representing a video
frame.

In addition, if the `videoCodecOperation` member of the
[VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure pointed to by
`pCreateInfo`->pVideoProfile is
`VK_VIDEO_CODEC_OPERATION_DECODE_H264_BIT_KHR` and the
`pictureLayout` member of the [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md)
structure provided in the [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)::`pNext` chain is
not `VK_VIDEO_DECODE_H264_PICTURE_LAYOUT_PROGRESSIVE_KHR`, then the
created video session supports _interlaced_ frames and each [DPB
slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) maintained by the created video session can instead refer to
separate top field and bottom field [reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture)
that together can represent a full video frame.
In this case, it is up to the application, driven by the video content,
whether it associates any individual DPB slot with separate top and/or
bottom field pictures or a single picture representing a full frame.

The created video session can be used to perform video coding operations
using video frames up to the maximum size specified in
`pCreateInfo`->maxCodedExtent.
The minimum frame size allowed is implicitly derived from
[VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)::`minCodedExtent`, as returned by
[vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile
specified by `pCreateInfo`->pVideoProfile.
Accordingly, the created video session is said to be created with a
`minCodedExtent` equal to that.

In case of video session objects created with a video encode operation,
implementations may return the
`VK_ERROR_INVALID_VIDEO_STD_PARAMETERS_KHR` error if any of the
specified Video Std parameters do not adhere to the syntactic or semantic
requirements of the used video compression standard, or if values derived
from parameters according to the rules defined by the used video compression
standard do not adhere to the capabilities of the video compression standard
or the implementation.

**NOTE**
Applications should not rely on the
`VK_ERROR_INVALID_VIDEO_STD_PARAMETERS_KHR` error being returned by any
command as a means to verify Video Std parameters, as implementations are
not required to report the error in any specific set of cases.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pVideoSession` must be a valid pointer to a `VkVideoSessionKHR` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_INVALID_VIDEO_STD_PARAMETERS_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`
* `VK_ERROR_VIDEO_STD_VERSION_NOT_SUPPORTED_KHR`

## See Also

reflink:VK_KHR_video_queue, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), `VkVideoSessionKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateVideoSessionKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [VkVideoDecodeH264ProfileInfoKHR](VkVideoDecodeH264ProfileInfoKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
