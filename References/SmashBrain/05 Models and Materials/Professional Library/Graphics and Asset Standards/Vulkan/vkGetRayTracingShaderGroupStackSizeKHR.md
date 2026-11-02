---
title: "vkGetRayTracingShaderGroupStackSizeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetRayTracingShaderGroupStackSizeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetRayTracingShaderGroupStackSizeKHR - Query ray tracing pipeline shader group shader stack size

## C Specification

To query the pipeline stack size of shaders in a shader group in the ray
tracing pipeline, call:

```c
VkDeviceSize vkGetRayTracingShaderGroupStackSizeKHR(
    VkDevice                                    device,
    VkPipeline                                  pipeline,
    uint32_t                                    group,
    VkShaderGroupShaderKHR                      groupShader);
```

## Parameters

  * `device` is the logical device containing the ray tracing pipeline.
  * `pipeline` is the ray tracing pipeline object containing the shader
    groups.
  * `group` is the index of the shader group to query.
  * `groupShader` is the type of shader from the group to query.

## Description

The return value is the ray tracing pipeline stack size in bytes for the
specified shader as called from the specified shader group.

### Valid Usage
  * 
    `pipeline` must be a ray tracing pipeline
  * 
    The value of `group` must be less than the number of shader groups
    in `pipeline`
  * 
    The shader identified by `groupShader` in `group` must not be
    `VK_SHADER_UNUSED_KHR`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pipeline` must be a valid `VkPipeline` handle
*  `groupShader` must be a valid `VkShaderGroupShaderKHR` value
*  `pipeline` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_KHR_ray_tracing_pipeline, `VkDevice`, `VkPipeline`, `VkShaderGroupShaderKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetRayTracingShaderGroupStackSizeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
