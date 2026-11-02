---
title: "vkCmdCudaLaunchKernelNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc"
license: "CC-BY-4.0"
---

# vkCmdCudaLaunchKernelNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCudaLaunchKernelNV - Dispatch compute work items

## C Specification

To record a CUDA kernel launch, call:

```c
void vkCmdCudaLaunchKernelNV(
    VkCommandBuffer                             commandBuffer,
    const VkCudaLaunchInfoNV*                   pLaunchInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pLaunchInfo` is a pointer to a [VkCudaLaunchInfoNV](VkCudaLaunchInfoNV.md) structure
    in which the grid (similar to workgroup) dimension, function handle and
    related arguments are defined.

## Description

When the command is executed, a global workgroup consisting of
$`gridDimX` {times} `gridDimY` {times} `gridDimZ`$ local
workgroups is assembled.

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pLaunchInfo` must be a valid pointer to a valid [VkCudaLaunchInfoNV](VkCudaLaunchInfoNV.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdCudaLaunchKernelNV is not affected by conditional rendering

## See Also

reflink:VK_NV_cuda_kernel_launch, [VkCommandBuffer](VkCommandBuffer.md), [VkCudaLaunchInfoNV](VkCudaLaunchInfoNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCudaLaunchKernelNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCudaLaunchInfoNV](VkCudaLaunchInfoNV.md).
