---
title: "VkRayTracingPipelineInterfaceCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkRayTracingPipelineInterfaceCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRayTracingPipelineInterfaceCreateInfoKHR - Structure specifying additional interface information when using libraries

## C Specification

The `VkRayTracingPipelineInterfaceCreateInfoKHR` structure is defined
as:

```c
typedef struct VkRayTracingPipelineInterfaceCreateInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           maxPipelineRayPayloadSize;
    uint32_t           maxPipelineRayHitAttributeSize;
} VkRayTracingPipelineInterfaceCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `maxPipelineRayPayloadSize` is the maximum payload size in bytes
    used by any shader in the pipeline.
  * `maxPipelineRayHitAttributeSize` is the maximum attribute structure
    size in bytes used by any shader in the pipeline.

## Description

`maxPipelineRayPayloadSize` is calculated as the maximum size of the
block (in bytes) declared in the `RayPayloadKHR` or
`IncomingRayPayloadKHR` storage classes.
`maxPipelineRayHitAttributeSize` is calculated as the maximum size of
any block (in bytes) declared in the `HitAttributeKHR`
or `HitObjectAttributeEXT`
storage class.
As variables in these storage classes do not have explicit offsets, the size
should be calculated as if each variable has a
[scalar alignment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-alignment-requirements) equal to the largest
scalar alignment of any of the block's members.

**NOTE**
There is no explicit upper limit for `maxPipelineRayPayloadSize`, but in
practice it should be kept as small as possible.
Similar to invocation local memory, it must be allocated for each shader
invocation and for devices which support many simultaneous invocations, this
storage can rapidly be exhausted, resulting in failure.

### Valid Usage
  * 
    `maxPipelineRayHitAttributeSize` must be less than or equal to
    [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`maxRayHitAttributeSize`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RAY_TRACING_PIPELINE_INTERFACE_CREATE_INFO_KHR`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_ray_tracing_pipeline, [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRayTracingPipelineInterfaceCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkStructureType](VkStructureType.md).
