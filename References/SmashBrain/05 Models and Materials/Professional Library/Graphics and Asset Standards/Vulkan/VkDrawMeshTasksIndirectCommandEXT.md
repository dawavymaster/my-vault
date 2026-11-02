---
title: "VkDrawMeshTasksIndirectCommandEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# VkDrawMeshTasksIndirectCommandEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDrawMeshTasksIndirectCommandEXT - Structure specifying a mesh tasks draw indirect command

## C Specification

The `VkDrawMeshTasksIndirectCommandEXT` structure is defined as:

```c
typedef struct VkDrawMeshTasksIndirectCommandEXT {
    uint32_t    groupCountX;
    uint32_t    groupCountY;
    uint32_t    groupCountZ;
} VkDrawMeshTasksIndirectCommandEXT;
```

## Members

  * `groupCountX` is the number of local workgroups to dispatch in the X
    dimension.
  * `groupCountY` is the number of local workgroups to dispatch in the Y
    dimension.
  * `groupCountZ` is the number of local workgroups to dispatch in the Z
    dimension.

## Description

The members of `VkDrawMeshTasksIndirectCommandEXT` have the same meaning
as the similarly named parameters of [vkCmdDrawMeshTasksEXT](vkCmdDrawMeshTasksEXT.md).

### Valid Usage

  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    contains a shader using the `TaskEXT` {ExecutionModel},
    `groupCountX` must be less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupCount`[0]
  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    contains a shader using the `TaskEXT` {ExecutionModel},
    `groupCountY` must be less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupCount`[1]
  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    contains a shader using the `TaskEXT` {ExecutionModel},
    `groupCountZ` must be less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupCount`[2]
  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    contains a shader using the `TaskEXT` {ExecutionModel}, the product
    of `groupCountX`, `groupCountY` and `groupCountZ` must be
    less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxTaskWorkGroupTotalCount`
  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    does not contain a shader using the `TaskEXT` {ExecutionModel},
    `groupCountX` must be less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupCount`[0]
  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    does not contain a shader using the `TaskEXT` {ExecutionModel},
    `groupCountY` must be less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupCount`[1]
  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    does not contain a shader using the `TaskEXT` {ExecutionModel},
    `groupCountZ` must be less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupCount`[2]
  * 
    If the current pipeline bound to `VK_PIPELINE_BIND_POINT_GRAPHICS`
    does not contain a shader using the `TaskEXT` {ExecutionModel}, the
    product of `groupCountX`, `groupCountY` and `groupCountZ`
    must be less than or equal to
    [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md)::`maxMeshWorkGroupTotalCount`

## See Also

reflink:VK_EXT_mesh_shader, [vkCmdDrawMeshTasksIndirectEXT](vkCmdDrawMeshTasksIndirectEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDrawMeshTasksIndirectCommandEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceMeshShaderPropertiesEXT](VkPhysicalDeviceMeshShaderPropertiesEXT.md), [vkCmdDrawMeshTasksEXT](vkCmdDrawMeshTasksEXT.md), [vkCmdDrawMeshTasksIndirectEXT](vkCmdDrawMeshTasksIndirectEXT.md).
