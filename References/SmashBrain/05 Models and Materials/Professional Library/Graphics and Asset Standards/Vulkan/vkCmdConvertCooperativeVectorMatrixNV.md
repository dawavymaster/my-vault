---
title: "vkCmdConvertCooperativeVectorMatrixNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkCmdConvertCooperativeVectorMatrixNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdConvertCooperativeVectorMatrixNV - Convert a cooperative vector matrix from one layout and type to another

## C Specification

To convert a matrix to another layout and type, call:

```c
void vkCmdConvertCooperativeVectorMatrixNV(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    infoCount,
    const VkConvertCooperativeVectorMatrixInfoNV* pInfos);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `infoCount` is the number of layout conversions to perform.
  * `pInfos` is a pointer to an array of
    [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md) structures containing
    information about the layout conversion.

## Description

This command does the same conversions as
[vkConvertCooperativeVectorMatrixNV](vkConvertCooperativeVectorMatrixNV.md), but executes on the device.
One conversion is performed for each of the `infoCount` elements of
`pInfos`.

This command's execution is synchronized using
`VK_PIPELINE_STAGE_2_CONVERT_COOPERATIVE_VECTOR_MATRIX_BIT_NV`.

### Valid Usage
  * 
    For each element of `pInfos`, `srcData`.deviceAddress must be a
    valid `VkDeviceAddress`
  * 
    For each element of `pInfos`, `dstData`.deviceAddress must be a
    valid `VkDeviceAddress`
  * 
    For each element of `pInfos`, `srcData`.deviceAddress must be
    64 byte aligned
  * 
    For each element of `pInfos`, `dstData`.deviceAddress must be
    64 byte aligned
  * 
    For each element of `pInfos`, `srcSize` must be large enough to
    contain the source matrix, based either on the standard matrix layout or
    based on the size filled out by [vkConvertCooperativeVectorMatrixNV](vkConvertCooperativeVectorMatrixNV.md)
  * 
    For each element of `pInfos`, the value pointed to by `pDstSize`
    must be large enough to contain the destination matrix, based either on
    the standard matrix layout or based on the size filled out by
    [vkConvertCooperativeVectorMatrixNV](vkConvertCooperativeVectorMatrixNV.md)
  * 
    Memory accessed by the sources and destinations of all of the
    conversions must not overlap

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfos` must be a valid pointer to an array of `infoCount` valid [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `infoCount` must be greater than `0`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdConvertCooperativeVectorMatrixNV is not affected by conditional rendering

## See Also

reflink:VK_NV_cooperative_vector, [VkCommandBuffer](VkCommandBuffer.md), [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdConvertCooperativeVectorMatrixNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md), [vkConvertCooperativeVectorMatrixNV](vkConvertCooperativeVectorMatrixNV.md).
