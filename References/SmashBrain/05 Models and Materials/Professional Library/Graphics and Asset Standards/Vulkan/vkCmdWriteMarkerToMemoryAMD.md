---
title: "vkCmdWriteMarkerToMemoryAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdWriteMarkerToMemoryAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdWriteMarkerToMemoryAMD - Execute a pipelined write of a marker value into a memory range

## C Specification

To write a 32-bit marker value into memory as a pipelined operation, call:

```c
void vkCmdWriteMarkerToMemoryAMD(
    VkCommandBuffer                             commandBuffer,
    const VkMemoryMarkerInfoAMD*                pInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pInfo` specifies a pointer to a [VkMemoryMarkerInfoAMD](VkMemoryMarkerInfoAMD.md)
    structure defining parameters of this command.

## Description

When `vkCmdWriteMarkerToMemoryAMD` is submitted to a queue, it defines
an execution dependency between prior operations and writing the marker
value, as well as a memory dependency from earlier
[buffer marker write commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffer-markers).

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes operations performed by operations that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) in the pipeline stage
identified by `pInfo`->stage.
It additionally includes other [buffer marker write
commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffer-markers) that occur earlier in [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) that specified either the same `pInfo`->stage or a
stage that is [logically earlier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-order).

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes only the buffer marker write.

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes)
includes only accesses performed by other [buffer
marker write commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffer-markers).

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
empty.

The access scope for buffer marker writes falls under the
`VK_ACCESS_TRANSFER_WRITE_BIT` flag, and is performed by either
`pInfo`->stage or `VK_PIPELINE_STAGE_TRANSFER_BIT`.
[Synchronization commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization) should specify this access
flag and both pipeline stages when defining dependencies with this command.

**NOTE**
Similar to [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md), if an implementation is unable to
write a marker at any specific pipeline stage, it may instead do so at any
logically later stage.

**NOTE**
Implementations may only support a limited number of pipelined marker write
operations in flight at a given time.
Thus an excessive number of marker write operations may degrade command
execution performance.

### Valid Usage
  * 
    The [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature must
    be enabled
  * 
    `pInfo`->stage must include only stages that are valid for the
    queue family that was used to create the command pool that
    `commandBuffer` was allocated from
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    `pInfo`->dstFlags must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    `pInfo`->dstFlags must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If `pInfo`->dstFlags includes
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`, the buffer from which
    `pInfo`->dstRange was queried must have been created with
    `VK_BUFFER_CREATE_PROTECTED_BIT`
  * 
    If `pInfo`->dstFlags does not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`, the buffer from which
    `pInfo`->dstRange was queried must have been created without
    `VK_BUFFER_CREATE_PROTECTED_BIT`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfo` must be a valid pointer to a valid [VkMemoryMarkerInfoAMD](VkMemoryMarkerInfoAMD.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|Action
```

### Conditional Rendering
vkCmdWriteMarkerToMemoryAMD is not affected by conditional rendering

## See Also

reflink:VK_AMD_buffer_marker, reflink:VK_KHR_device_address_commands, [VkCommandBuffer](VkCommandBuffer.md), [VkMemoryMarkerInfoAMD](VkMemoryMarkerInfoAMD.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdWriteMarkerToMemoryAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkMemoryMarkerInfoAMD](VkMemoryMarkerInfoAMD.md), [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md).
