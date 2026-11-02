---
title: "VkPhysicalDeviceMeshShaderFeaturesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceMeshShaderFeaturesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceMeshShaderFeaturesEXT - Structure describing mesh shading features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceMeshShaderFeaturesEXT` structure is defined as:

```c
typedef struct VkPhysicalDeviceMeshShaderFeaturesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           taskShader;
    VkBool32           meshShader;
    VkBool32           multiviewMeshShader;
    VkBool32           primitiveFragmentShadingRateMeshShader;
    VkBool32           meshShaderQueries;
} VkPhysicalDeviceMeshShaderFeaturesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `taskShader` specifies whether task shaders
    are supported.
    If this feature is not enabled, the `VK_SHADER_STAGE_TASK_BIT_EXT`
    and `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT` enum values must not be
    used.
  *  `meshShader` specifies whether mesh shaders
    are supported.
    If this feature is not enabled, the `VK_SHADER_STAGE_MESH_BIT_EXT`
    and `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT` enum values must not be
    used.
  *  `multiviewMeshShader` specifies
    whether the implementation supports [`multiview`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiview) rendering within a render pass, with mesh shaders.
    If this feature is not enabled, then a pipeline compiled against a
    subpass with a non-zero view mask must not include a mesh shader.
  * 
    `primitiveFragmentShadingRateMeshShader` indicates that the
    implementation supports the [primitive fragment shading rate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-primitive) in mesh shaders.
  *  `meshShaderQueries` indicates that
    the implementation supports creating query pools using the
    `VK_QUERY_TYPE_MESH_PRIMITIVES_GENERATED_EXT` query type and
    statistic queries containing the
    `VK_QUERY_PIPELINE_STATISTIC_TASK_SHADER_INVOCATIONS_BIT_EXT` and
    `VK_QUERY_PIPELINE_STATISTIC_MESH_SHADER_INVOCATIONS_BIT_EXT` flags.

## Description

If the `VkPhysicalDeviceMeshShaderFeaturesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceMeshShaderFeaturesEXT`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

The corresponding features of the [VkPhysicalDeviceMeshShaderFeaturesNV](VkPhysicalDeviceMeshShaderFeaturesNV.md)
structure must match those in `VkPhysicalDeviceMeshShaderFeaturesEXT`.

### Valid Usage
  * 
    If `multiviewMeshShader` is enabled then
    `VkPhysicalDeviceMultiviewFeaturesKHR`::`multiview` must also
    be enabled
  * 
    If `primitiveFragmentShadingRateMeshShader` is enabled then
    [VkPhysicalDeviceFragmentShadingRateFeaturesKHR](VkPhysicalDeviceFragmentShadingRateFeaturesKHR.md)::`primitiveFragmentShadingRate`
    must also be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_MESH_SHADER_FEATURES_EXT`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_EXT_mesh_shader, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceMeshShaderFeaturesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkPhysicalDeviceFragmentShadingRateFeaturesKHR](VkPhysicalDeviceFragmentShadingRateFeaturesKHR.md), [VkPhysicalDeviceMeshShaderFeaturesNV](VkPhysicalDeviceMeshShaderFeaturesNV.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
