---
title: "VkPhysicalDeviceRayTracingPipelinePropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceRayTracingPipelinePropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceRayTracingPipelinePropertiesKHR - Properties of the physical device for ray tracing

## C Specification

The `VkPhysicalDeviceRayTracingPipelinePropertiesKHR` structure is
defined as:

```c
typedef struct VkPhysicalDeviceRayTracingPipelinePropertiesKHR {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           shaderGroupHandleSize;
    uint32_t           maxRayRecursionDepth;
    uint32_t           maxShaderGroupStride;
    uint32_t           shaderGroupBaseAlignment;
    uint32_t           shaderGroupHandleCaptureReplaySize;
    uint32_t           maxRayDispatchInvocationCount;
    uint32_t           shaderGroupHandleAlignment;
    uint32_t           maxRayHitAttributeSize;
} VkPhysicalDeviceRayTracingPipelinePropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `shaderGroupHandleSize` is the size in bytes of the shader header.
  *  `maxRayRecursionDepth` is the
    maximum number of levels of ray recursion allowed in a trace command.
  *  `maxShaderGroupStride` is the
    maximum stride in bytes allowed between shader groups in the shader
    binding table.
  * `shaderGroupBaseAlignment` is the required: alignment in bytes for
    the base of the shader binding table.
  * `shaderGroupHandleCaptureReplaySize` is the number of bytes for the
    information required to do capture and replay for shader group handles.
  * `maxRayDispatchInvocationCount` is the maximum number of ray
    generation shader invocations which may be produced by a single
    [vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md) or [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md) command.
  * `shaderGroupHandleAlignment` is the required: alignment in bytes for
    each entry in a shader binding table.
    The value must be a power of two.
  * `maxRayHitAttributeSize` is the maximum size in bytes for a ray
    attribute structure.

## Description

If the `VkPhysicalDeviceRayTracingPipelinePropertiesKHR` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

Limits specified by this structure must match those specified with the same
name in [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_RAY_TRACING_PIPELINE_PROPERTIES_KHR`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_KHR_ray_tracing_pipeline, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceRayTracingPipelinePropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md), [VkStructureType](VkStructureType.md), [vkCmdTraceRaysIndirectKHR](vkCmdTraceRaysIndirectKHR.md), [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md).
