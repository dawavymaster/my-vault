---
title: "vkCmdPushConstants"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkCmdPushConstants

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdPushConstants - Update the values of push constants

## C Specification

To update push constants, call:

```c
void vkCmdPushConstants(
    VkCommandBuffer                             commandBuffer,
    VkPipelineLayout                            layout,
    VkShaderStageFlags                          stageFlags,
    uint32_t                                    offset,
    uint32_t                                    size,
    const void*                                 pValues);
```

## Parameters

  * `commandBuffer` is the command buffer in which the push constant
    update will be recorded.
  * `layout` is the pipeline layout used to program the push constant
    updates.
  * `stageFlags` is a bitmask of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) specifying
    the shader stages that will use the push constants in the updated range.
  * `offset` is the start offset of the push constant range to update,
    in units of bytes.
  * `size` is the size of the push constant range to update, in units of
    bytes.
  * `pValues` is a pointer to an array of `size` bytes containing
    the new push constant values.

## Description

When a command buffer begins recording, all push constant values are
undefined:.
Reads of undefined: push constant values by the executing shader return
undefined: values.

Push constant values can be updated incrementally, causing shader stages in
`stageFlags` to read the new data from `pValues` for push constants
modified by this command, while still reading the previous data for push
constants not modified by this command.
When a [bound pipeline command](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-bindpoint-commands) is issued,
the bound pipeline's layout must be compatible with the layouts used to set
the values of all push constants in the pipeline layout's push constant
ranges, as described in [Pipeline Layout
Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility).
Binding a pipeline with a layout that is not compatible with the push
constant layout does not disturb the push constant values.

**NOTE**
As `stageFlags` needs to include all flags the relevant push constant
ranges were created with, any flags that are not supported by the queue
family that the `VkCommandPool` used to allocate `commandBuffer` was
created on are ignored.

### Valid Usage

  * 
    If `commandBuffer` is a secondary command buffer, it must have
    begun with
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pSamplerHeapBindInfo`
    equal to `NULL`
  * 
    If `commandBuffer` is a secondary command buffer, it must have
    begun with
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pResourceHeapBindInfo`
    equal to `NULL`

  * 
    For each byte in the range specified by `offset` and `size` and
    for each shader stage in `stageFlags`, there must be a push
    constant range in `layout` that includes that byte and that stage
  * 
    For each byte in the range specified by `offset` and `size` and
    for each push constant range that overlaps that byte, `stageFlags`
    must include all stages in that push constant range's
    [VkPushConstantRange](VkPushConstantRange.md)::`stageFlags`
  * 
    `offset` must be a multiple of `4`
  * 
    `size` must be a multiple of `4`
  * 
    `offset` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPushConstantsSize`
  * 
    `size` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPushConstantsSize` minus
    `offset`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `stageFlags` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  `pValues` must be a valid pointer to an array of `size` bytes
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `size` must be greater than `0`
*  Both of `commandBuffer`, and `layout` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdPushConstants is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineLayout](VkPipelineLayout.md), tlink:VkShaderStageFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdPushConstants).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPushConstantRange](VkPushConstantRange.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md).
