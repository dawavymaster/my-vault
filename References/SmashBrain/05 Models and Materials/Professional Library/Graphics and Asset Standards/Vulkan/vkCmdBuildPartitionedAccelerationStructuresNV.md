---
title: "vkCmdBuildPartitionedAccelerationStructuresNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCmdBuildPartitionedAccelerationStructuresNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBuildPartitionedAccelerationStructuresNV - Command for building a PTLAS

## C Specification

To build a partitioned top level acceleration structure, call:

```c
void vkCmdBuildPartitionedAccelerationStructuresNV(
    VkCommandBuffer                             commandBuffer,
    const VkBuildPartitionedAccelerationStructureInfoNV* pBuildInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `pBuildInfo` is a pointer to a
    [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md) structure containing
    parameters required for building a PTLAS.

## Description

Accesses to the acceleration structure scratch memory as identified by the
[VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`scratchData` must
be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
(`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR` |
`VK_ACCESS_ACCELERATION_STRUCTURE_WRITE_BIT_KHR`).

Accesses to each
[VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`srcAccelerationStructureData`
and
[VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`dstAccelerationStructureData`
must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR` or
`VK_ACCESS_ACCELERATION_STRUCTURE_WRITE_BIT_KHR`, as appropriate.

Accesses to memory with input data as identified by any used values of
[VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`srcInfos` and
[VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`srcInfosCount`
must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_INDIRECT_COMMAND_READ_BIT`.

### Valid Usage
  * 
    The [`VkPhysicalDevicePartitionedAccelerationStructureFeaturesNV`::`partitionedAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-partitionedAccelerationStructure)
    feature must be enabled
  * 
    The count specified in `pBuildInfo`->input.instanceCount for the
    build operation must not exceed the value provided in
    `pInfo`->instanceCount when calling
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md) to determine
    the memory size
  * 
    The count specified in
    `pBuildInfo`->input.maxInstancePerPartitionCount for the build
    operation must not exceed the value provided in
    `pInfo`->maxInstancePerPartitionCount when calling
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md) to determine
    the memory size
  * 
    The count specified in `pBuildInfo`->input.partitionCount for the
    build operation must not exceed the value provided in
    `pInfo`->partitionCount when calling
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md) to determine
    the memory size
  * 
    The count specified in
    `pBuildInfo`->input.maxInstanceInGlobalPartitionCount for the build
    operation must not exceed the value provided in
    `pInfo`->maxInstanceInGlobalPartitionCount when calling
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md) to determine
    the memory size
  * 
    The scratch memory for the partitioned acceleration structure build
    specified in `pBuildInfo`->scratchData must be greater than or
    equal to the scratch size queried with
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md)
  * 
    `pBuildInfo`->scratchData must be aligned to `256` bytes
  * 
    The destination memory of the partitioned acceleration structure build
    specified in `pBuildInfo`->dstAccelerationStructureData must be
    greater than or equal to the size queried with
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md)
  * 
    `pBuildInfo`->srcAccelerationStructureData must be aligned to `256`
    bytes
  * 
    `pBuildInfo`->dstAccelerationStructureData must be aligned to `256`
    bytes
  * 
    The number of inputs specified in `pBuildInfo`->srcInfos must be
    greater than or equal to `pBuildInfo`->srcInfosCount
  * 
    The memory region containing the acceleration structure at address
    `pBuildInfo`->srcAccelerationStructureData must not overlap with
    scratch memory region at address `pBuildInfo`->scratchData
  * 
    The memory region containing the acceleration structure at address
    `pBuildInfo`->dstAccelerationStructureData must not overlap with
    scratch memory region at address `pBuildInfo`->scratchData
  * 
    If the source and destination acceleration structures are not the same,
    the memory regions containing the acceleration structures at addresses
    `pBuildInfo`->srcAccelerationStructureData and
    `pBuildInfo`->dstAccelerationStructureData must not overlap with
    each other
  * 
    `pBuildInfo`->scratchData must be a device address allocated to the
    application from a buffer created with the
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage flag set
  * 
    `pBuildInfo`->srcInfos and `pBuildInfo`->srcInfosCount must be
    device addresses allocated to the application from buffers created with
    the
    `VK_BUFFER_USAGE_ACCELERATION_STRUCTURE_BUILD_INPUT_READ_ONLY_BIT_KHR`
    usage flag set
  * 
    `pBuildInfo`->srcAccelerationStructureData and
    `pBuildInfo`->dstAccelerationStructureData must be device addresses
    allocated to the application from buffers created with the
    `VK_BUFFER_USAGE_ACCELERATION_STRUCTURE_STORAGE_BIT_KHR` usage flag
    set

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBuildInfo` must be a valid pointer to a valid [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md) structure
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
vkCmdBuildPartitionedAccelerationStructuresNV is not affected by conditional rendering

## See Also

reflink:VK_NV_partitioned_acceleration_structure, [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md), [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBuildPartitionedAccelerationStructuresNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md), [VkCommandBuffer](VkCommandBuffer.md), [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md).
