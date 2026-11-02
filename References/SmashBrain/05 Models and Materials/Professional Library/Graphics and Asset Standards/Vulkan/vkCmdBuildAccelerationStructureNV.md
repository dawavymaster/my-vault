---
title: "vkCmdBuildAccelerationStructureNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCmdBuildAccelerationStructureNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBuildAccelerationStructureNV - Build an acceleration structure

## C Specification

To build an acceleration structure for the ``VK_NV_ray_tracing``
extension call:

```c
void vkCmdBuildAccelerationStructureNV(
    VkCommandBuffer                             commandBuffer,
    const VkAccelerationStructureInfoNV*        pInfo,
    VkBuffer                                    instanceData,
    VkDeviceSize                                instanceOffset,
    VkBool32                                    update,
    VkAccelerationStructureNV                   dst,
    VkAccelerationStructureNV                   src,
    VkBuffer                                    scratch,
    VkDeviceSize                                scratchOffset);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pInfo` contains the shared information for the acceleration
    structure's structure.
  * `instanceData` is the buffer containing an array of
    [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md) structures defining
    acceleration structures.
    This parameter must be `NULL` for bottom level acceleration structures.
  * `instanceOffset` is the offset in bytes (relative to the start of
    `instanceData`) at which the instance data is located.
  * `update` specifies whether to update the `dst` acceleration
    structure with the data in `src`.
  * `dst` is a pointer to the target acceleration structure for the
    build.
  * `src` is a pointer to an existing acceleration structure that is to
    be used to update the `dst` acceleration structure.
  * `scratch` is the `VkBuffer` that will be used as scratch memory
    for the build.
  * `scratchOffset` is the offset in bytes relative to the start of
    `scratch` that will be used as a scratch memory.

## Description

Accesses to `dst`, `src`, and `scratch` must be
[synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR` or
`VK_ACCESS_ACCELERATION_STRUCTURE_WRITE_BIT_KHR`.

### Valid Usage
  * 
    `geometryCount` must be less than or equal to
    [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md)::`maxGeometryCount`
  * 
    `dst` must have been created with compatible
    [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md) where
    [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)::`type` and
    [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)::`flags` are identical,
    [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)::`instanceCount` and
    [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)::`geometryCount` for `dst`
    are greater than or equal to the build size and each geometry in
    [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)::`pGeometries` for `dst` has
    greater than or equal to the number of vertices, indices, and AABBs
  * 
    If `update` is `VK_TRUE`, `src` must not be
    dlink:VK_NULL_HANDLE
  * 
    If `update` is `VK_TRUE`, `src` must have previously been
    constructed with
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_UPDATE_BIT_NV` set in
    [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)::`flags` in the original build
  * 
    If `update` is `VK_FALSE`, the `size` member of the
    `VkMemoryRequirements` structure returned from a call to
    [vkGetAccelerationStructureMemoryRequirementsNV](vkGetAccelerationStructureMemoryRequirementsNV.md) with
    [VkAccelerationStructureMemoryRequirementsInfoNV](VkAccelerationStructureMemoryRequirementsInfoNV.md)::`accelerationStructure`
    set to `dst` and
    [VkAccelerationStructureMemoryRequirementsInfoNV](VkAccelerationStructureMemoryRequirementsInfoNV.md)::`type` set to
    `VK_ACCELERATION_STRUCTURE_MEMORY_REQUIREMENTS_TYPE_BUILD_SCRATCH_NV`
    must be less than or equal to the size of `scratch` minus
    `scratchOffset`
  * 
    If `update` is `VK_TRUE`, the `size` member of the
    `VkMemoryRequirements` structure returned from a call to
    [vkGetAccelerationStructureMemoryRequirementsNV](vkGetAccelerationStructureMemoryRequirementsNV.md) with
    [VkAccelerationStructureMemoryRequirementsInfoNV](VkAccelerationStructureMemoryRequirementsInfoNV.md)::`accelerationStructure`
    set to `dst` and
    [VkAccelerationStructureMemoryRequirementsInfoNV](VkAccelerationStructureMemoryRequirementsInfoNV.md)::`type` set to
    `VK_ACCELERATION_STRUCTURE_MEMORY_REQUIREMENTS_TYPE_UPDATE_SCRATCH_NV`
    must be less than or equal to the size of `scratch` minus
    `scratchOffset`
  * 
    `scratch` must have been created with the
    `VK_BUFFER_USAGE_RAY_TRACING_BIT_NV` usage flag set
  * 
    If `instanceData` is not dlink:VK_NULL_HANDLE, `instanceData`
    must have been created with the
    `VK_BUFFER_USAGE_RAY_TRACING_BIT_NV` usage flag set
  * 
    Each
    [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md)::`accelerationStructureReference`
    value in `instanceData` must be a value obtained from
    [vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md) for a bottom level acceleration
    structure
  * 
    If `update` is `VK_TRUE`, then objects that were previously
    active must not be made inactive as per
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure-inactive-prims](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure-inactive-prims)
  * 
    If `update` is `VK_TRUE`, then objects that were previously
    inactive must not be made active as per
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure-inactive-prims](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure-inactive-prims)
  * 
    If `update` is `VK_TRUE`, the `src` and `dst` objects
    must either be the same object or not have any
    [memory aliasing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing)
  * 
    `dst` must be bound completely and contiguously to a single
    `VkDeviceMemory` object via
    `vkBindAccelerationStructureMemoryNV`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfo` must be a valid pointer to a valid [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md) structure
*  If `instanceData` is not dlink:VK_NULL_HANDLE, `instanceData` must be a valid `VkBuffer` handle
*  `dst` must be a valid `VkAccelerationStructureNV` handle
*  If `src` is not dlink:VK_NULL_HANDLE, `src` must be a valid `VkAccelerationStructureNV` handle
*  `scratch` must be a valid `VkBuffer` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  Each of `commandBuffer`, `dst`, `instanceData`, `scratch`, and `src` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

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
vkCmdBuildAccelerationStructureNV is not affected by conditional rendering

## See Also

reflink:VK_NV_ray_tracing, [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md), `VkAccelerationStructureNV`, `VkBool32`, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBuildAccelerationStructureNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md), [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md), [VkAccelerationStructureMemoryRequirementsInfoNV](VkAccelerationStructureMemoryRequirementsInfoNV.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md), [vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md), [vkGetAccelerationStructureMemoryRequirementsNV](vkGetAccelerationStructureMemoryRequirementsNV.md).
