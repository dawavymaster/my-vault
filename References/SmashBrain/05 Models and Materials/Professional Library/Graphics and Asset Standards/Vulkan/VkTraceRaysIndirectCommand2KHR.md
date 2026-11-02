---
title: "VkTraceRaysIndirectCommand2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/raytracing.adoc"
license: "CC-BY-4.0"
---

# VkTraceRaysIndirectCommand2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/raytracing.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTraceRaysIndirectCommand2KHR - Structure specifying the parameters of an indirect trace ray command with indirect shader binding tables

## C Specification

The `VkTraceRaysIndirectCommand2KHR` structure is defined as:

```c
typedef struct VkTraceRaysIndirectCommand2KHR {
    VkDeviceAddress    raygenShaderRecordAddress;
    VkDeviceSize       raygenShaderRecordSize;
    VkDeviceAddress    missShaderBindingTableAddress;
    VkDeviceSize       missShaderBindingTableSize;
    VkDeviceSize       missShaderBindingTableStride;
    VkDeviceAddress    hitShaderBindingTableAddress;
    VkDeviceSize       hitShaderBindingTableSize;
    VkDeviceSize       hitShaderBindingTableStride;
    VkDeviceAddress    callableShaderBindingTableAddress;
    VkDeviceSize       callableShaderBindingTableSize;
    VkDeviceSize       callableShaderBindingTableStride;
    uint32_t           width;
    uint32_t           height;
    uint32_t           depth;
} VkTraceRaysIndirectCommand2KHR;
```

## Members

  * `raygenShaderRecordAddress` is a `VkDeviceAddress` of the ray
    generation shader binding table record used by this command.
  * `raygenShaderRecordSize` is a `VkDeviceSize` number of bytes
    corresponding to the ray generation shader binding table record at base
    address `raygenShaderRecordAddress`.
  * `missShaderBindingTableAddress` is a `VkDeviceAddress` of the
    first record in the miss shader binding table used by this command.
  * `missShaderBindingTableSize` is a `VkDeviceSize` number of
    bytes corresponding to the total size of the miss shader binding table
    at `missShaderBindingTableAddress` that may be accessed by this
    command.
  * `missShaderBindingTableStride` is a `VkDeviceSize` number of
    bytes between records of the miss shader binding table.
  * `hitShaderBindingTableAddress` is a `VkDeviceAddress` of the
    first record in the hit shader binding table used by this command.
  * `hitShaderBindingTableSize` is a `VkDeviceSize` number of
    bytes corresponding to the total size of the hit shader binding table at
    `hitShaderBindingTableAddress` that may be accessed by this command.
  * `hitShaderBindingTableStride` is a `VkDeviceSize` number of
    bytes between records of the hit shader binding table.
  * `callableShaderBindingTableAddress` is a `VkDeviceAddress` of
    the first record in the callable shader binding table used by this
    command.
  * `callableShaderBindingTableSize` is a `VkDeviceSize` number
    of bytes corresponding to the total size of the callable shader binding
    table at `callableShaderBindingTableAddress` that may be accessed by
    this command.
  * `callableShaderBindingTableStride` is a `VkDeviceSize` number
    of bytes between records of the callable shader binding table.
  * `width` is the width of the ray trace query dimensions.
  * `height` is the height of the ray trace query dimensions.
  * `depth` is the depth of the ray trace query dimensions.

## Description

The members of `VkTraceRaysIndirectCommand2KHR` have the same meaning as
the similarly named parameters of [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md).

Indirect shader binding table buffer parameters must satisfy the same
memory alignment and binding requirements as their counterparts in
[vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md) and [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md).

### Valid Usage

  * 
    `raygenShaderRecordAddress` must be a device address allocated to
    the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `raygenShaderRecordAddress` must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `missShaderBindingTableAddress` must be a device address allocated to
    the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `missShaderBindingTableAddress` must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `missShaderBindingTableStride` must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleAlignment`
  * 
    `missShaderBindingTableStride` must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxShaderGroupStride`
  * 
    `hitShaderBindingTableAddress` must be a device address allocated to
    the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `hitShaderBindingTableAddress` must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `hitShaderBindingTableStride` must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleAlignment`
  * 
    `hitShaderBindingTableStride` must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxShaderGroupStride`
  * 
    `callableShaderBindingTableAddress` must be a device address allocated
    to the application from a buffer created with the
    `VK_BUFFER_USAGE_SHADER_BINDING_TABLE_BIT_KHR` usage flag set
  * 
    `callableShaderBindingTableAddress` must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupBaseAlignment`
  * 
    `callableShaderBindingTableStride` must be a multiple of
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleAlignment`
  * 
    `callableShaderBindingTableStride` must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxShaderGroupStride`
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_MISS_SHADERS_BIT_KHR`, the
    entries in the table identified by `missShaderBindingTableAddress`
    accessed as a result of this command in order to execute a miss shader
    must not be zero
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_ANY_HIT_SHADERS_BIT_KHR`,
    entries in the table identified by `hitShaderBindingTableAddress`
    accessed as a result of this command in order to execute an any-hit
    shader must not be zero
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_CLOSEST_HIT_SHADERS_BIT_KHR`,
    entries in the table identified by `hitShaderBindingTableAddress`
    accessed as a result of this command in order to execute a closest hit
    shader must not be zero
  * 
    If the bound ray tracing pipeline was created with `flags` that
    included
    `VK_PIPELINE_CREATE_RAY_TRACING_NO_NULL_INTERSECTION_SHADERS_BIT_KHR`,
    entries in the table identified by `hitShaderBindingTableAddress`
    accessed as a result of this command in order to execute an intersection
    shader must not be zero
  * 
    Any non-zero hit shader group entries in the table identified by
    `hitShaderBindingTableAddress` accessed by this call from a geometry
    with a `geometryType` of `VK_GEOMETRY_TYPE_TRIANGLES_KHR` must
    have been created with
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_KHR`
  * 
    Any non-zero hit shader group entries in the table identified by
    `hitShaderBindingTableAddress` accessed by this call from a geometry
    with a `geometryType` of `VK_GEOMETRY_TYPE_AABBS_KHR` must have
    been created with
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR`

  * 
    `width` must be less than or equal to
    $[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[0]
    {times} [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupSize`[0]$
  * 
    `height` must be less than or equal to
    $[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[1]
    {times} [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupSize`[1]$
  * 
    `depth` must be less than or equal to
    $[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupCount`[2]
    {times} [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxComputeWorkGroupSize`[2]$
  * 
    $`width` {times} `height` {times} `depth`$ must be less
    than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxRayDispatchInvocationCount`

### Valid Usage (Implicit)
*  `raygenShaderRecordAddress` must be a valid `VkDeviceAddress` value
*  `missShaderBindingTableAddress` must be a valid `VkDeviceAddress` value
*  `hitShaderBindingTableAddress` must be a valid `VkDeviceAddress` value
*  `callableShaderBindingTableAddress` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_KHR_ray_tracing_maintenance1, reflink:VK_KHR_ray_tracing_pipeline, `VkDeviceAddress`, `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTraceRaysIndirectCommand2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md), [vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md), [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md).
