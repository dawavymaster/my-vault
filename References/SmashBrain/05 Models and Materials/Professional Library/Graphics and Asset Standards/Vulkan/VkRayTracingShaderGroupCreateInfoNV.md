---
title: "VkRayTracingShaderGroupCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkRayTracingShaderGroupCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRayTracingShaderGroupCreateInfoNV - Structure specifying shaders in a shader group

## C Specification

The `VkRayTracingShaderGroupCreateInfoNV` structure is defined as:

```c
typedef struct VkRayTracingShaderGroupCreateInfoNV {
    VkStructureType                   sType;
    const void*                       pNext;
    VkRayTracingShaderGroupTypeKHR    type;
    uint32_t                          generalShader;
    uint32_t                          closestHitShader;
    uint32_t                          anyHitShader;
    uint32_t                          intersectionShader;
} VkRayTracingShaderGroupCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` is the type of hit group specified in this structure.
  * `generalShader` is the index of the ray generation, miss, or
    callable shader from
    [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages` in the group if
    the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_GENERAL_NV`, and
    `VK_SHADER_UNUSED_NV` otherwise.
  * `closestHitShader` is the optional index of the closest hit shader
    from [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages` in the group
    if the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_NV` or
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_NV`, and
    `VK_SHADER_UNUSED_NV` otherwise.
  * `anyHitShader` is the optional index of the any-hit shader from
    [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages` in the group if
    the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_NV` or
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_NV`, and
    `VK_SHADER_UNUSED_NV` otherwise.
  * `intersectionShader` is the index of the intersection shader from
    [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages` in the group if
    the shader group has `type` of
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_NV`, and
    `VK_SHADER_UNUSED_NV` otherwise.

## Description

### Valid Usage
  * 
    If `type` is `VK_RAY_TRACING_SHADER_GROUP_TYPE_GENERAL_NV` then
    `generalShader` must be a valid index into
    [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages` referring to a
    shader of `VK_SHADER_STAGE_RAYGEN_BIT_NV`,
    `VK_SHADER_STAGE_MISS_BIT_NV`, or
    `VK_SHADER_STAGE_CALLABLE_BIT_NV`
  * 
    If `type` is `VK_RAY_TRACING_SHADER_GROUP_TYPE_GENERAL_NV` then
    `closestHitShader`, `anyHitShader`, and `intersectionShader`
    must be `VK_SHADER_UNUSED_NV`
  * 
    If `type` is
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_PROCEDURAL_HIT_GROUP_NV` then
    `intersectionShader` must be a valid index into
    [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages` referring to a
    shader of `VK_SHADER_STAGE_INTERSECTION_BIT_NV`
  * 
    If `type` is
    `VK_RAY_TRACING_SHADER_GROUP_TYPE_TRIANGLES_HIT_GROUP_NV` then
    `intersectionShader` must be `VK_SHADER_UNUSED_NV`
  * 
    `closestHitShader` must be either `VK_SHADER_UNUSED_NV` or a
    valid index into [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages`
    referring to a shader of `VK_SHADER_STAGE_CLOSEST_HIT_BIT_NV`
  * 
    `anyHitShader` must be either `VK_SHADER_UNUSED_NV` or a valid
    index into [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md)::`pStages`
    referring to a shader of `VK_SHADER_STAGE_ANY_HIT_BIT_NV`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RAY_TRACING_SHADER_GROUP_CREATE_INFO_NV`
*  `pNext` must be `NULL`
*  `type` must be a valid [VkRayTracingShaderGroupTypeKHR](VkRayTracingShaderGroupTypeKHR.md) value

## See Also

reflink:VK_NV_ray_tracing, [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkRayTracingShaderGroupTypeKHR](VkRayTracingShaderGroupTypeKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRayTracingShaderGroupCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRayTracingPipelineCreateInfoNV](VkRayTracingPipelineCreateInfoNV.md), [VkRayTracingShaderGroupTypeKHR](VkRayTracingShaderGroupTypeKHR.md), [VkStructureType](VkStructureType.md).
