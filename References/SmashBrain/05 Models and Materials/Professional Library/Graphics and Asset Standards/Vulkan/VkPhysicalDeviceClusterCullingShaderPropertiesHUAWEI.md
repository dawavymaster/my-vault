---
title: "VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI - Structure describing cluster culling shader properties supported by an implementation

## C Specification

The `VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI` structure is
defined as:

```c
typedef struct VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxWorkGroupCount[3];
    uint32_t           maxWorkGroupSize[3];
    uint32_t           maxOutputClusterCount;
    VkDeviceSize       indirectBufferOffsetAlignment;
} VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `maxWorkGroupCount`[3] is the maximum number of local workgroups
    that can be launched by a single command.
    These three values represent the maximum local workgroup count in the X,
    Y, and Z dimensions, respectively.
    In the current implementation, the values of Y and Z are both implicitly
    set as one.
    groupCountX of DrawCluster command must be less than or equal to
    maxWorkGroupCount[0].
  * `maxWorkGroupSize`[3] is the maximum size of a local workgroup.
    These three values represent the maximum local workgroup size in the X,
    Y, and Z dimensions, respectively.
    The x, y, and z sizes, as specified by the `LocalSize`
or `LocalSizeId`
    execution mode or by the object decorated by the WorkgroupSize
    decoration in shader modules, must be less than or equal to the
    corresponding limit.
    In the current implementation, the maximum workgroup size of the X
    dimension is 32, the others are 1.
  * `maxOutputClusterCount` is the maximum number of output clusters a
    single cluster culling shader workgroup can emit.
  * `indirectBufferOffsetAlignment` indicates the alignment for cluster
    drawing command buffer stride.
    [vkCmdDrawClusterIndirectHUAWEI](vkCmdDrawClusterIndirectHUAWEI.md)::`offset` must be a multiple
    of this value.

## Description

If the `VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_CLUSTER_CULLING_SHADER_PROPERTIES_HUAWEI`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_HUAWEI_cluster_culling_shader, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceClusterCullingShaderPropertiesHUAWEI).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md), [vkCmdDrawClusterIndirectHUAWEI](vkCmdDrawClusterIndirectHUAWEI.md).
