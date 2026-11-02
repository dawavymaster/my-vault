---
title: "vkCmdControlVideoCodingKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkCmdControlVideoCodingKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdControlVideoCodingKHR - Control video coding parameters

## C Specification

To apply dynamic controls to the bound video session object, call:

```c
void vkCmdControlVideoCodingKHR(
    VkCommandBuffer                             commandBuffer,
    const VkVideoCodingControlInfoKHR*          pCodingControlInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pCodingControlInfo` is a pointer to a
    `VkVideoCodingControlInfoKHR` structure specifying the control
    parameters.

## Description

The control parameters provided in this call are applied to the video
session at the time the command executes on the device and are in effect
until a subsequent call to this command with the same video session bound
changes the corresponding control parameters.

A newly created video session must be reset before performing video coding
operations using it by including `VK_VIDEO_CODING_CONTROL_RESET_BIT_KHR`
in `pCodingControlInfo`->flags.
The reset operation also returns all DPB slots of the video session to the
[inactive state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb-slot-states).
Correspondingly, any DPB slot index associated with the
[bound reference picture resources](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#bound-reference-picture-resources) is
removed.

For encode sessions, the reset operation returns [rate
control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control) configuration to implementation default settings and sets the
[video encode quality level](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quality-level) to zero.

After video coding operations are performed using a video session, the reset
operation can be used to return the video session to the same _initial_
state as after the reset of a newly created video session.
This can be used, for example, when different video sequences are needed to
be processed with the same video session object.

If `pCodingControlInfo`->flags includes
`VK_VIDEO_CODING_CONTROL_ENCODE_RATE_CONTROL_BIT_KHR`, then the command
replaces the [rate control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-rate-control) configuration maintained
by the video session with the configuration specified in the
[VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md) structure included in the
`pCodingControlInfo`->pNext chain.

If `pCodingControlInfo`->flags includes
`VK_VIDEO_CODING_CONTROL_ENCODE_QUALITY_LEVEL_BIT_KHR`, then the command
changes the current [video encode quality level](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quality-level) to
the value specified in the `qualityLevel` member of the
[VkVideoEncodeQualityLevelInfoKHR](VkVideoEncodeQualityLevelInfoKHR.md) structure included in the
`pCodingControlInfo`->pNext chain.

### Valid Usage
  * 
    If `pCodingControlInfo`->flags does not include
    `VK_VIDEO_CODING_CONTROL_RESET_BIT_KHR`, then the bound video
    session must not be in [uninitialized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-session-uninitialized)
    state at the time the command is executed on the device
  * 
    If the bound video session was not created with an encode operation,
    then `pCodingControlInfo`->flags must not include
    `VK_VIDEO_CODING_CONTROL_ENCODE_RATE_CONTROL_BIT_KHR` or
    `VK_VIDEO_CODING_CONTROL_ENCODE_QUALITY_LEVEL_BIT_KHR`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pCodingControlInfo` must be a valid pointer to a valid `VkVideoCodingControlInfoKHR` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_VIDEO_DECODE_BIT_KHR`, or `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called inside of a video coding scope
*  `commandBuffer` must be a primary [VkCommandBuffer](VkCommandBuffer.md)

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary|Outside|Inside|VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Action
```

### Conditional Rendering
vkCmdControlVideoCodingKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_video_queue, [VkCommandBuffer](VkCommandBuffer.md), `VkVideoCodingControlInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdControlVideoCodingKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkVideoEncodeQualityLevelInfoKHR](VkVideoEncodeQualityLevelInfoKHR.md), [VkVideoEncodeRateControlInfoKHR](VkVideoEncodeRateControlInfoKHR.md).
