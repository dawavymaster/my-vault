---
title: "vkCmdWriteAccelerationStructuresPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCmdWriteAccelerationStructuresPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdWriteAccelerationStructuresPropertiesNV - Write acceleration structure result parameters to query results.

## C Specification

To query acceleration structure size parameters for the
``VK_NV_ray_tracing`` extension call:

```c
void vkCmdWriteAccelerationStructuresPropertiesNV(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    accelerationStructureCount,
    const VkAccelerationStructureNV*            pAccelerationStructures,
    VkQueryType                                 queryType,
    VkQueryPool                                 queryPool,
    uint32_t                                    firstQuery);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `accelerationStructureCount` is the count of acceleration structures
    for which to query the property.
  * `pAccelerationStructures` is a pointer to an array of existing
    previously built acceleration structures.
  * `queryType` is a [VkQueryType](VkQueryType.md) value specifying the type of
    queries managed by the pool.
  * `queryPool` is the query pool that will manage the results of the
    query.
  * `firstQuery` is the first query index within the query pool that
    will contain the `accelerationStructureCount` number of results.

## Description

Accesses to any of the acceleration structures listed in
`pAccelerationStructures` must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR`.

### Valid Usage
  * 
    `queryPool` must have been created with a `queryType` matching
    `queryType`
  * 
    The queries identified by `queryPool` and `firstQuery` must be
    _unavailable_
  * 
    `accelerationStructure` must be bound completely and contiguously
    to a single `VkDeviceMemory` object via
    `vkBindAccelerationStructureMemoryNV`
  * 
    All acceleration structures in `pAccelerationStructures` must have
    been built prior to the execution of this command
  * 
    All acceleration structures in `pAccelerationStructures` must have
    been built with
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_COMPACTION_BIT_KHR` if
    `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_NV`
  * 
    `queryType` must be
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_NV`
  * 
    All acceleration structures in `pAccelerationStructures` must have
    been constructed prior to the execution of this command on the device

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pAccelerationStructures` must be a valid pointer to an array of `accelerationStructureCount` valid `VkAccelerationStructureNV` handles
*  `queryType` must be a valid [VkQueryType](VkQueryType.md) value
*  `queryPool` must be a valid `VkQueryPool` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `accelerationStructureCount` must be greater than `0`
*  Each of `commandBuffer`, `queryPool`, and the elements of `pAccelerationStructures` must have been created, allocated, or retrieved from the same `VkDevice`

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
vkCmdWriteAccelerationStructuresPropertiesNV is not affected by conditional rendering

## See Also

reflink:VK_NV_ray_tracing, `VkAccelerationStructureNV`, [VkCommandBuffer](VkCommandBuffer.md), `VkQueryPool`, [VkQueryType](VkQueryType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdWriteAccelerationStructuresPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkQueryType](VkQueryType.md).
