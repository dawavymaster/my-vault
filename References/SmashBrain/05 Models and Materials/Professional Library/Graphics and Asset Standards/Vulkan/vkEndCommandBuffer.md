---
title: "vkEndCommandBuffer"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkEndCommandBuffer

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkEndCommandBuffer - Finish recording a command buffer

## C Specification

To complete recording of a command buffer, call:

```c
VkResult vkEndCommandBuffer(
    VkCommandBuffer                             commandBuffer);
```

## Parameters

  * `commandBuffer` is the command buffer to complete recording.

## Description

The command buffer must have been in the [recording state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle), and, if successful, is moved to the
[executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

If there was an error during recording, the application will be notified by
an unsuccessful return code returned by `vkEndCommandBuffer`, and the
command buffer will be moved to the [invalid
state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

In case the application recorded one or more [video
encode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations) into the command buffer, implementations may return the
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

### Valid Usage
  * 
    `commandBuffer` must be in the [recording state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    If `commandBuffer` is a primary command buffer, there must not be
    an active render pass instance
  * 
    All queries made [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active) during the
    recording of `commandBuffer` must have been made inactive
  * 
    Conditional rendering must not be
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-conditional-rendering)
  * 
    There must be no video session object bound
  * 
    If `commandBuffer` is a secondary command buffer, there must not be
    an outstanding `vkCmdBeginDebugUtilsLabelEXT` command recorded to
    `commandBuffer` that has not previously been ended by a call to
    [vkCmdEndDebugUtilsLabelEXT](vkCmdEndDebugUtilsLabelEXT.md)
  * 
    If `commandBuffer` is a secondary command buffer, there must not be
    an outstanding `vkCmdDebugMarkerBeginEXT` command recorded to
    `commandBuffer` that has not previously been ended by a call to
    [vkCmdDebugMarkerEndEXT](vkCmdDebugMarkerEndEXT.md)
  * 
    `commandBuffer` must not have any shader instrumentation
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-instrumentation-active)

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_VIDEO_STD_PARAMETERS_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkEndCommandBuffer).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkResult](VkResult.md), [vkCmdDebugMarkerEndEXT](vkCmdDebugMarkerEndEXT.md), [vkCmdEndDebugUtilsLabelEXT](vkCmdEndDebugUtilsLabelEXT.md).
