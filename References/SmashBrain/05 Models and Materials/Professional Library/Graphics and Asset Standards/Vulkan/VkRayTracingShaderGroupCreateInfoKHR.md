---
title: "VkRayTracingShaderGroupCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkRayTracingShaderGroupCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRayTracingShaderGroupCreateInfoKHR - Structure specifying shaders in a shader group

## C Specification

The `VkRayTracingShaderGroupCreateInfoKHR` structure is defined as:

```c
typedef struct VkRayTracingShaderGroupCreateInfoKHR {
    VkStructureType                   sType;
    const void*                       pNext;
    VkRayTracingShaderGroupTypeKHR    type;
    uint32_t                          generalShader;
    uint32_t                          closestHitShader;
    uint32_t                          anyHitShader;
    uint32_t                          intersectionShader;
    const void*                       pShaderGroupCaptureReplayHandle;
} VkRayTracingShaderGroupCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` is the type of hit group specified in this structure.
  * `generalShader` is the index of the ray generation, miss, or
    callable shader from
    [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` in the group if
    the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_GENERAL_KHR`, and
    `VK_SHADER_UNUSED_KHR` otherwise.
  * `closestHitShader` is the optional index of the closest hit shader
    from [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` in the group
    if the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_KHR` or
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR`, and
    `VK_SHADER_UNUSED_KHR` otherwise.
  * `anyHitShader` is the optional index of the any-hit shader from
    [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` in the group if
    the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_KHR` or
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR`, and
    `VK_SHADER_UNUSED_KHR` otherwise.
  * `intersectionShader` is the index of the intersection shader from
    [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` in the group if
    the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR`, and
    `VK_SHADER_UNUSED_KHR` otherwise.
  * `pShaderGroupCaptureReplayHandle` is `NULL` or a pointer to replay
    information for this shader group queried from
    [vkGetRayTracingCaptureReplayShaderGroupHandlesKHR](vkGetRayTracingCaptureReplayShaderGroupHandlesKHR.md), as described in
    [Ray Tracing Capture Replay](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-tracing-capture-replay).
    Ignored if
    [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md)::`rayTracingPipelineShaderGroupHandleCaptureReplay`
    is `VK_FALSE`.

## Description

If the pipeline is created with `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR` and
the [pipelineLibraryGroupHandles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineLibraryGroupHandles)
feature is enabled, `pShaderGroupCaptureReplayHandle` is inherited by
all pipelines which link against this pipeline and remains bitwise identical
for any pipeline which references this pipeline library.

### Valid Usage
  * 
    If `type` is `VK_RAY_TRACING_SHADER_GROUP_TYPE_GENERAL_KHR` then
    `generalShader` must be a valid index into the list of shaders,
    formed by shaders in
    [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` and the shaders
    imported from pipeline libraries, referring to a shader of
    `VK_SHADER_STAGE_RAYGEN_BIT_KHR`,
    `VK_SHADER_STAGE_MISS_BIT_KHR`, or
    `VK_SHADER_STAGE_CALLABLE_BIT_KHR`
  * 
    If `type` is `VK_RAY_TRACING_SHADER_GROUP_TYPE_GENERAL_KHR` then
    `closestHitShader`, `anyHitShader`, and `intersectionShader`
    must be `VK_SHADER_UNUSED_KHR`
  * 
    If `type` is
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_KHR` then
    `intersectionShader` must be a valid index into the list of
    shaders, formed by shaders in
    [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` and the shaders
    imported from pipeline libraries, referring to a shader of
    `VK_SHADER_STAGE_INTERSECTION_BIT_KHR`
  * 
    If `type` is
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_KHR` then
    `intersectionShader` must be `VK_SHADER_UNUSED_KHR`
  * 
    `closestHitShader` must be either `VK_SHADER_UNUSED_KHR` or a
    valid index into the list of shaders, formed by shaders in
    [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` and the shaders
    imported from pipeline libraries, referring to a shader of
    `VK_SHADER_STAGE_CLOSEST_HIT_BIT_KHR`
  * 
    `anyHitShader` must be either `VK_SHADER_UNUSED_KHR` or a valid
    index into the list of shaders, formed by shaders in
    [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pStages` and the shaders
    imported from pipeline libraries, referring to a shader of
    `VK_SHADER_STAGE_ANY_HIT_BIT_KHR`
  * 
    If
    [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md)::`rayTracingPipelineShaderGroupHandleCaptureReplayMixed`
    is `VK_FALSE` then `pShaderGroupCaptureReplayHandle` must not
    be provided if it has not been provided on a previous call to ray
    tracing pipeline creation
  * 
    If
    [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md)::`rayTracingPipelineShaderGroupHandleCaptureReplayMixed`
    is `VK_FALSE` then the caller must guarantee that no ray tracing
    pipeline creation commands with `pShaderGroupCaptureReplayHandle`
    provided execute simultaneously with ray tracing pipeline creation
    commands without `pShaderGroupCaptureReplayHandle` provided

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RAY_TRACING_SHADER_GROUP_CREATE_INFO_KHR`
*  `pNext` must be `NULL`
*  `type` must be a valid [VkRayTracingShaderGroupTypeKHR](VkRayTracingShaderGroupTypeKHR.md) value

## See Also

reflink:VK_KHR_ray_tracing_pipeline, [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingShaderGroupTypeKHR](VkRayTracingShaderGroupTypeKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRayTracingShaderGroupCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingShaderGroupTypeKHR](VkRayTracingShaderGroupTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetRayTracingCaptureReplayShaderGroupHandlesKHR](vkGetRayTracingCaptureReplayShaderGroupHandlesKHR.md).
