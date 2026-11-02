---
title: "vkCmdCopyAccelerationStructureNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyAccelerationStructureNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCopyAccelerationStructureNV - Copy an acceleration structure

## C Specification

To copy an acceleration structure for the ``VK_NV_ray_tracing``
extension call:

```c
void vkCmdCopyAccelerationStructureNV(
    VkCommandBuffer                             commandBuffer,
    VkAccelerationStructureNV                   dst,
    VkAccelerationStructureNV                   src,
    VkCopyAccelerationStructureModeKHR          mode);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `dst` is the target acceleration structure for the copy.
  * `src` is the source acceleration structure for the copy.
  * `mode` is a [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md) value
    specifying additional operations to perform during the copy.

## Description

Accesses to `src` and `dst` must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) or the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages), and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR` or
`VK_ACCESS_ACCELERATION_STRUCTURE_WRITE_BIT_KHR` as appropriate.

### Valid Usage

  * 
    `mode` must be
    `VK_COPY_ACCELERATION_STRUCTURE_MODE_COMPACT_KHR` or
    `VK_COPY_ACCELERATION_STRUCTURE_MODE_CLONE_KHR`
  * 
    If `mode` is `VK_COPY_ACCELERATION_STRUCTURE_MODE_COMPACT_KHR`,
    `src` must have been constructed with
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_COMPACTION_BIT_KHR` in the
    build
  * 
    The range of `src` accessed by this command must be fully backed by
    physical memory
  * 
    The range of `dst` accessed by this command must be fully backed by
    physical memory
  * 
    The range of memory backing `dst` that is accessed by this command
    must not overlap the memory backing `src` that is accessed by this
    command
  * 
    If `mode` is `VK_COPY_ACCELERATION_STRUCTURE_MODE_CLONE_KHR`,
    the memory pointed to by `dst` must be at least as large as the
    size of `src`, as reported by
    [vkWriteAccelerationStructuresPropertiesKHR](vkWriteAccelerationStructuresPropertiesKHR.md) or
    [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md) with a query type of
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SIZE_KHR`
  * 
    If `mode` is `VK_COPY_ACCELERATION_STRUCTURE_MODE_COMPACT_KHR`,
    the memory pointed to by `dst` must be at least as large as the
    compacted size of `src`, as reported by
    [vkWriteAccelerationStructuresPropertiesKHR](vkWriteAccelerationStructuresPropertiesKHR.md) or
    [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md) with a query type of
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_KHR`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `dst` must be a valid `VkAccelerationStructureNV` handle
*  `src` must be a valid `VkAccelerationStructureNV` handle
*  `mode` must be a valid [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md) value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  Each of `commandBuffer`, `dst`, and `src` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT|Action
```

### Conditional Rendering
vkCmdCopyAccelerationStructureNV is not affected by conditional rendering

## See Also

reflink:VK_NV_ray_tracing, `VkAccelerationStructureNV`, [VkCommandBuffer](VkCommandBuffer.md), [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyAccelerationStructureNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md), [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), [vkWriteAccelerationStructuresPropertiesKHR](vkWriteAccelerationStructuresPropertiesKHR.md).
