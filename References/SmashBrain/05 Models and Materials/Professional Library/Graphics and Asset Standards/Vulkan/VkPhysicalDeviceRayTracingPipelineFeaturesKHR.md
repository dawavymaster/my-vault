---
title: "VkPhysicalDeviceRayTracingPipelineFeaturesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceRayTracingPipelineFeaturesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceRayTracingPipelineFeaturesKHR - Structure describing the ray tracing features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceRayTracingPipelineFeaturesKHR` structure is defined
as:

```c
typedef struct VkPhysicalDeviceRayTracingPipelineFeaturesKHR {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           rayTracingPipeline;
    VkBool32           rayTracingPipelineShaderGroupHandleCaptureReplay;
    VkBool32           rayTracingPipelineShaderGroupHandleCaptureReplayMixed;
    VkBool32           rayTracingPipelineTraceRaysIndirect;
    VkBool32           rayTraversalPrimitiveCulling;
} VkPhysicalDeviceRayTracingPipelineFeaturesKHR;
```

## Members

This structure describes the following features:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `rayTracingPipeline` indicates
    whether the implementation supports the ray tracing pipeline
    functionality.
    See [Ray Tracing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-tracing).
  * 
    `rayTracingPipelineShaderGroupHandleCaptureReplay` indicates whether
    the implementation supports saving and reusing shader group handles,
    e.g. for trace capture and replay.
  * 
    `rayTracingPipelineShaderGroupHandleCaptureReplayMixed` indicates
    whether the implementation supports reuse of shader group handles being
    arbitrarily mixed with creation of non-reused shader group handles.
    If this is `VK_FALSE`, all reused shader group handles must be
    specified before any non-reused handles may be created.
  * 
    `rayTracingPipelineTraceRaysIndirect` indicates whether the
    implementation supports indirect ray tracing commands, e.g.
    [vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md).
  * 
    `rayTraversalPrimitiveCulling` indicates whether the implementation
    supports [primitive culling during ray
    traversal](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-traversal-culling-primitive).

## Description

If the `VkPhysicalDeviceRayTracingPipelineFeaturesKHR` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceRayTracingPipelineFeaturesKHR`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage
  * 
    If `rayTracingPipelineShaderGroupHandleCaptureReplayMixed` is
    `VK_TRUE`, `rayTracingPipelineShaderGroupHandleCaptureReplay`
    must also be `VK_TRUE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RAY_TRACING_PIPELINE_FEATURES_KHR`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_KHR_ray_tracing_pipeline, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceRayTracingPipelineFeaturesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkStructureType](VkStructureType.md), [vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
