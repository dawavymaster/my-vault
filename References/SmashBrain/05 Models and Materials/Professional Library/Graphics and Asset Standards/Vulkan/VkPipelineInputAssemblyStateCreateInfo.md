---
title: "VkPipelineInputAssemblyStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# VkPipelineInputAssemblyStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineInputAssemblyStateCreateInfo - Structure specifying parameters of a newly created pipeline input assembly state

## C Specification

Drawing can be achieved in two modes:

  * [Programmable Mesh Shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-mesh-shading), the mesh shader
    assembles primitives, or
  * [Programmable Primitive Shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing-primitive-shading), the input
    primitives are assembled as follows.

Each draw is made up of zero or more vertices and zero or more instances,
which are processed by the device and result in the assembly of primitives.
Primitives are assembled according to the `pInputAssemblyState` member
of the [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) structure, which is of type
`VkPipelineInputAssemblyStateCreateInfo`:

```c
typedef struct VkPipelineInputAssemblyStateCreateInfo {
    VkStructureType                            sType;
    const void*                                pNext;
    VkPipelineInputAssemblyStateCreateFlags    flags;
    VkPrimitiveTopology                        topology;
    VkBool32                                   primitiveRestartEnable;
} VkPipelineInputAssemblyStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `topology` is a [VkPrimitiveTopology](VkPrimitiveTopology.md) defining the primitive
    topology, as described below.
  * `primitiveRestartEnable` controls whether a special vertex index
    value is treated as restarting the assembly of primitives.
    This enable only applies to indexed draws ([vkCmdDrawIndexed](vkCmdDrawIndexed.md),
    [vkCmdDrawMultiIndexedEXT](vkCmdDrawMultiIndexedEXT.md),
    and [vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md)), and the special index value is
    either 0xFFFFFFFF when the `indexType` parameter of
Vulkan 1.4 or
[vkCmdBindIndexBuffer2](vkCmdBindIndexBuffer2.md) or
    [vkCmdBindIndexBuffer](vkCmdBindIndexBuffer.md) is equal to `VK_INDEX_TYPE_UINT32`;
    0xFF when `indexType` is equal to `VK_INDEX_TYPE_UINT8`;
    or 0xFFFF when `indexType` is equal to `VK_INDEX_TYPE_UINT16`.
    Primitive restart is not allowed for "`list`" topologies, unless one of
    the features [`primitiveTopologyPatchListRestart`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveTopologyPatchListRestart) (for
    `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`) or
    [`primitiveTopologyListRestart`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveTopologyListRestart) (for all other list topologies) is
    enabled.
    If the [`primitiveRestartIndex`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveRestartIndex)
    feature is enabled, [vkCmdSetPrimitiveRestartIndexEXT](vkCmdSetPrimitiveRestartIndexEXT.md) can be used
    to set a custom index for primitive restart.

## Description

Restarting the assembly of primitives discards the most recent index values
if those elements formed an incomplete primitive, and restarts the primitive
assembly using the subsequent indices, but only assembling the immediately
following element through the end of the originally specified elements.
The primitive restart index value comparison is performed before adding the
`vertexOffset` value to the index value.

### Valid Usage
  * 
    If
    the [`primitiveTopologyListRestart`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveTopologyListRestart) feature is not enabled, and
    `topology` is `VK_PRIMITIVE_TOPOLOGY_POINT_LIST`,
    `VK_PRIMITIVE_TOPOLOGY_LINE_LIST`,
    `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST`,
    `VK_PRIMITIVE_TOPOLOGY_LINE_LIST_WITH_ADJACENCY`, or
    `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST_WITH_ADJACENCY`,
    `primitiveRestartEnable` must be `VK_FALSE`
  * 
    If
    the [`primitiveTopologyPatchListRestart`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveTopologyPatchListRestart) feature is not enabled, and
    `topology` is `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`,
    `primitiveRestartEnable` must be `VK_FALSE`
  * 
    If the [`geometryShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-geometryShader) feature is not
    enabled, `topology` must not be any of
    `VK_PRIMITIVE_TOPOLOGY_LINE_LIST_WITH_ADJACENCY`,
    `VK_PRIMITIVE_TOPOLOGY_LINE_STRIP_WITH_ADJACENCY`,
    `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_LIST_WITH_ADJACENCY` or
    `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_STRIP_WITH_ADJACENCY`
  * 
    If the [`tessellationShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tessellationShader) feature
    is not enabled, `topology` must not be
    `VK_PRIMITIVE_TOPOLOGY_PATCH_LIST`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`triangleFans`
    is `VK_FALSE`, `topology` must not be
    `VK_PRIMITIVE_TOPOLOGY_TRIANGLE_FAN`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_INPUT_ASSEMBLY_STATE_CREATE_INFO`
*  `pNext` must be `NULL`
*  `flags` must be `0`
*  `topology` must be a valid [VkPrimitiveTopology](VkPrimitiveTopology.md) value

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), tlink:VkPipelineInputAssemblyStateCreateFlags, [VkPrimitiveTopology](VkPrimitiveTopology.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineInputAssemblyStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkPrimitiveTopology](VkPrimitiveTopology.md), [VkStructureType](VkStructureType.md), [vkCmdBindIndexBuffer](vkCmdBindIndexBuffer.md), [vkCmdBindIndexBuffer2](vkCmdBindIndexBuffer2.md), [vkCmdDrawIndexed](vkCmdDrawIndexed.md), [vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md), [vkCmdDrawMultiIndexedEXT](vkCmdDrawMultiIndexedEXT.md), [vkCmdSetPrimitiveRestartIndexEXT](vkCmdSetPrimitiveRestartIndexEXT.md).
