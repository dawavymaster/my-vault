---
title: "vkCmdCopyAccelerationStructureKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyAccelerationStructureKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCopyAccelerationStructureKHR - Copy an acceleration structure

## C Specification

To copy an acceleration structure call:

```c
void vkCmdCopyAccelerationStructureKHR(
    VkCommandBuffer                             commandBuffer,
    const VkCopyAccelerationStructureInfoKHR*   pInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pInfo` is a pointer to a `VkCopyAccelerationStructureInfoKHR`
    structure defining the copy operation.

## Description

This command copies the `pInfo`->src acceleration structure to the
`pInfo`->dst acceleration structure in the manner specified by
`pInfo`->mode.

Accesses to `pInfo`->src and `pInfo`->dst must be
[synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) or the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages), and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR` or
`VK_ACCESS_ACCELERATION_STRUCTURE_WRITE_BIT_KHR` as appropriate.

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructure)
    feature must be enabled
  * 
    The source acceleration structure `pInfo`->src must have been
    constructed prior to the execution of this command on the device
  * 
    If the source acceleration structure `pInfo`->src was constructed
    through deserialization, all micromap arrays the acceleration structure
    references that were not replaced by an acceleration structure update
    command must have been deserialized using the serialized data of the
    corresponding micromaps used to originally build the acceleration
    structure prior to the execution of this command on the device

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfo` must be a valid pointer to a valid `VkCopyAccelerationStructureInfoKHR` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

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
vkCmdCopyAccelerationStructureKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_acceleration_structure, [VkCommandBuffer](VkCommandBuffer.md), `VkCopyAccelerationStructureInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyAccelerationStructureKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md).
