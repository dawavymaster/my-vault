---
title: "vkCmdBeginVideoCodingKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginVideoCodingKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBeginVideoCodingKHR - Begin video coding scope

## C Specification

To begin a video coding scope, call:

```c
void vkCmdBeginVideoCodingKHR(
    VkCommandBuffer                             commandBuffer,
    const VkVideoBeginCodingInfoKHR*            pBeginInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pBeginInfo` is a pointer to a [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md)
    structure specifying the parameters of the video coding scope, including
    the video session and video session parameters object to use.

## Description

After beginning a video coding scope, the video session object specified in
`pBeginInfo`->videoSession is _bound_ to the command buffer, and the
command buffer is ready to record video coding operations.
Similarly, if `pBeginInfo`->videoSessionParameters is not
`VK_NULL_HANDLE`, it is also _bound_ to the command buffer, and video
coding operations can refer to the codec-specific parameters stored in it.

This command also establishes the set of _bound reference picture resources_
that can be used as [reconstructed pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or
[reference pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) within the video coding scope.
Each element of this set consists of a [video
picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) and the [DPB slot](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot) index associated with it,
if there is one.

The set of bound reference picture resources is immutable within a video
coding scope, however, the DPB slot index associated with any of the bound
reference picture resources can change during the video coding scope in
response to video coding operations.

The [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md) structures provided as the elements of
`pBeginInfo`->pReferenceSlots are interpreted by this command as
follows:

  * If `slotIndex` is non-negative and `pPictureResource` is not
    `NULL`, then the [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources)
    defined by the [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md) structure pointed to
    by `pPictureResource` is added to the set of bound reference picture
    resources and is associated with the DPB slot index specified in
    `slotIndex`.
  * If `slotIndex` is non-negative and `pPictureResource` is `NULL`,
    then the DPB slot with index `slotIndex` is [deactivated](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) by this command.
  * If `slotIndex` is negative and `pPictureResource` is not `NULL`,
    then the [video picture resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resources) defined by
    the [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md) structure pointed to by
    `pPictureResource` is added to the set of bound reference picture
    resources without an associated DPB slot.
    Such a picture resource can be subsequently used as a
    [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) to associate it with a
    DPB slot.
  * If `slotIndex` is negative and `pPictureResource` is `NULL`,
    then the element is ignored.

**NOTE**
It is possible for multiple bound reference picture resources to be
associated with the same DPB slot index, or for a single bound reference
picture to refer to multiple separate reference pictures.
For example, in case of an [H.264 decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile) with
[interlaced frame support](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-interlaced-support) a single DPB
slot can refer to two separate pictures for the top and bottom fields.
Depending on the picture layout used by the [H.264
decode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-h264-profile), the following special cases may arise:

  * If the picture layout is
    `VK_VIDEO_DECODE_H264_PICTURE_LAYOUT_INTERLACED_INTERLEAVED_LINES_BIT_KHR`,
    then the top and bottom field pictures are physically co-located in the
    same video picture resource with even scanlines corresponding to the top
    field and odd scanlines corresponding to the bottom field, respectively.
  * If the picture layout is
    `VK_VIDEO_DECODE_H264_PICTURE_LAYOUT_INTERLACED_SEPARATE_PLANES_BIT_KHR`,
    then the top and bottom field pictures are stored in separate video
    picture resources (in separate subregions of the same image layer, in
    separate layers of the same image, or in entirely separate images),
    hence two elements of
    [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md)::`pReferenceSlots` can contain the
    same `slotIndex` but specify different video picture resources in
    their `pPictureResource` members.

All non-negative `slotIndex` values specified in the elements of
`pBeginInfo`->pReferenceSlots must identify DPB slots of the video
session that are in the [active state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states) at the time this
command is executed on the device.

**NOTE**
The application does not have to specify an entry in
`pBeginInfo`->pReferenceSlots corresponding to all active DPB slots of
the video session, but only for those which are intended to be used in the
video coding scope.
This way the application can avoid any potential runtime cost associated
with binding the corresponding picture resources to the command buffer.

In case of a video encode session, the application is also responsible for
providing information about the current [rate
control state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-state) configured for the video session by including an instance of
the [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) structure in the `pNext` chain
of `pBeginInfo`.
If no [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) is included, then the presence
of an empty [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) structure is implied which
indicates that the current [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes)
is `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR`.
The specified state must [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-state-matching) the
effective rate control state configured for the video session at the time
the recorded command is executed on the device.

**NOTE**
Including an instance of the [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) structure
in the `pNext` chain of `pBeginInfo` does not change the rate
control state configured for the video session, but only specifies the
expected rate control state configured at the time the recorded command is
executed on the device which allows the implementation to have information
about the configured rate control state at command buffer recording time.
In order to change the current rate control state of a video session, the
application has to issue an appropriate [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md)
command as described in the [Video Coding Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding-control)
and [Rate Control State](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-state) sections.

### Valid Usage
  * 
    The `VkCommandPool` that `commandBuffer` was allocated from
    must have been created with the same queue family index that
    `pBeginInfo`->videoSession was created with
  * 
    There must be no [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active) queries
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pBeginInfo`->videoSession must not have been created with
    `VK_VIDEO_SESSION_CREATE_PROTECTED_CONTENT_BIT_KHR`
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    then `pBeginInfo`->videoSession must have been created with
    `VK_VIDEO_SESSION_CREATE_PROTECTED_CONTENT_BIT_KHR`
  * 
    If `commandBuffer` is an unprotected command buffer,
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    and the `pPictureResource` member of any element of
    `pBeginInfo`->pReferenceSlots is not `NULL`, then
    `pPictureResource`->imageViewBinding for that element must not
    specify an image view created from a protected image
  * 
    If `commandBuffer` is a protected command buffer,
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    and the `pPictureResource` member of any element of
    `pBeginInfo`->pReferenceSlots is not `NULL`, then
    `pPictureResource`->imageViewBinding for that element must specify
    an image view created from a protected image
  * 
    If the `slotIndex` member of any element of
    `pBeginInfo`->pReferenceSlots is not negative, then it must specify
    the index of a DPB slot that is in the [active state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states)
    in `pBeginInfo`->videoSession at the time the command is executed on
    the device
  * 
    Each video picture resource specified by any non-`NULL`
    `pPictureResource` member specified in the elements of
    `pBeginInfo`->pReferenceSlots for which `slotIndex` is not
    negative must [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-picture-resource-matching) one of the
    video picture resources currently associated with the DPB slot index of
    `pBeginInfo`->videoSession specified by `slotIndex` at the time
    the command is executed on the device
  * 
    If `pBeginInfo`->videoSession was created with a video encode
    operation and the `pNext` chain of `pBeginInfo` does not include
    an instance of the [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) structure, then
    the [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) configured for
    `pBeginInfo`->videoSession at the time the command is executed on
    the device must be `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR`
  * 
    If `pBeginInfo`->videoSession was created with a video encode
    operation and the `pNext` chain of `pBeginInfo` includes an
    instance of the [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) structure, then it
    must [match](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-state-matching) the rate control
    state configured for `pBeginInfo`->videoSession at the time the
    command is executed on the device
  * 
    If `pBeginInfo`->videoSession was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H264_BIT_KHR`, the
    current [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is not
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR` or
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, and
    [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md)::`requiresGopRemainingFrames`
    is `VK_TRUE`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    `pBeginInfo`->videoSession was created with, then the `pNext`
    chain of `pBeginInfo` must include an instance of the
    [VkVideoEncodeH264GopRemainingFrameInfoKHR](VkVideoEncodeH264GopRemainingFrameInfoKHR.md) with its
    `useGopRemainingFrames` member set to `VK_TRUE`
  * 
    If `pBeginInfo`->videoSession was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_H265_BIT_KHR`, the
    current [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is not
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR` or
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, and
    [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md)::`requiresGopRemainingFrames`
    is `VK_TRUE`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    `pBeginInfo`->videoSession was created with, then the `pNext`
    chain of `pBeginInfo` must include an instance of the
    [VkVideoEncodeH265GopRemainingFrameInfoKHR](VkVideoEncodeH265GopRemainingFrameInfoKHR.md) with its
    `useGopRemainingFrames` member set to `VK_TRUE`
  * 
    If `pBeginInfo`->videoSession was created with the video codec
    operation `VK_VIDEO_CODEC_OPERATION_ENCODE_AV1_BIT_KHR`, the current
    [rate control mode](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control-modes) is not
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DEFAULT_KHR` or
    `VK_VIDEO_ENCODE_RATE_CONTROL_MODE_DISABLED_BIT_KHR`, and
    [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`requiresGopRemainingFrames`
    is `VK_TRUE`, as returned by
    [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the video profile the
    `pBeginInfo`->videoSession was created with, then the `pNext`
    chain of `pBeginInfo` must include an instance of the
    [VkVideoEncodeAV1GopRemainingFrameInfoKHR](VkVideoEncodeAV1GopRemainingFrameInfoKHR.md) with its
    `useGopRemainingFrames` member set to `VK_TRUE`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBeginInfo` must be a valid pointer to a valid [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_VIDEO_DECODE_BIT_KHR`, or `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `commandBuffer` must be a primary [VkCommandBuffer](VkCommandBuffer.md)

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary|Outside|Outside|VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Action + 
State
```

### Conditional Rendering
vkCmdBeginVideoCodingKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_video_queue, [VkCommandBuffer](VkCommandBuffer.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginVideoCodingKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkVideoBeginCodingInfoKHR](VkVideoBeginCodingInfoKHR.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoEncodeAV1GopRemainingFrameInfoKHR](VkVideoEncodeAV1GopRemainingFrameInfoKHR.md), [VkVideoEncodeH264CapabilitiesKHR](VkVideoEncodeH264CapabilitiesKHR.md), [VkVideoEncodeH264GopRemainingFrameInfoKHR](VkVideoEncodeH264GopRemainingFrameInfoKHR.md), [VkVideoEncodeH265CapabilitiesKHR](VkVideoEncodeH265CapabilitiesKHR.md), [VkVideoEncodeH265GopRemainingFrameInfoKHR](VkVideoEncodeH265GopRemainingFrameInfoKHR.md), [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md), [VkVideoPictureResourceInfoKHR](VkVideoPictureResourceInfoKHR.md), [VkVideoReferenceSlotInfoKHR](VkVideoReferenceSlotInfoKHR.md), [vkCmdControlVideoCodingKHR](vkCmdControlVideoCodingKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
