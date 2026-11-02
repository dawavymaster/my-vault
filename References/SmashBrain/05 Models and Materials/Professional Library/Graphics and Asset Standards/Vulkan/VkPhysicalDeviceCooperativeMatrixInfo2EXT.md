---
title: "VkPhysicalDeviceCooperativeMatrixInfo2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceCooperativeMatrixInfo2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceCooperativeMatrixInfo2EXT - Structure specifying cooperative matrix properties info

## C Specification

The `VkPhysicalDeviceCooperativeMatrixInfo2EXT` structure is defined as:

```c
typedef struct VkPhysicalDeviceCooperativeMatrixInfo2EXT {
    VkStructureType                sType;
    const void*                    pNext;
    VkScopeKHR                     scope;
    uint32_t                       invocations;
    uint32_t                       subgroupSize;
    VkCooperativeMatrixFlagsEXT    flags;
} VkPhysicalDeviceCooperativeMatrixInfo2EXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `scope` is the scope of the matrices, of type `VkScopeKHR`.
  * `invocations` is the number of invocations within the local
    workgroup.
    `invocations` is ignored unless `scope` is
    `VK_SCOPE_WORKGROUP_KHR`.
  * `subgroupSize` is the size of the subgroup.
  * `flags` is a bitmask of `VkCooperativeMatrixFlagBitsEXT`
    selecting which class of matrix properties are being queried.

## Description

If `subgroupSize` is equal to `0`, then the properties returned will be
valid for use with shaders that execute with a varying subgroup size, and
the returned properties are not guaranteed to be valid for any specific
effective subgroup size.

If `scope` is `VK_SCOPE_WORKGROUP_KHR`, `invocations` specifies
the number of invocations in the local workgroup, otherwise the properties
returned will be valid for all supported local workgroup sizes.

**NOTE**
If `scope` is `VK_SCOPE_WORKGROUP_KHR` scope, the retrieved
properties will only be valid for shaders in which `invocations` is a
multiple of the shader's effective subgroup size.

**NOTE**
The intended usage of `subgroupSize` is:

  * If the matrix will be used with a pipeline that enables
    `VK_PIPELINE_SHADER_STAGE_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT`
    or a shader that enables
    `VK_SHADER_CREATE_ALLOW_VARYING_SUBGROUP_SIZE_BIT_EXT`,
    or a SPIR-V module version 1.6 or later with no required subgroup size
    specified, the application should query the properties with
    `subgroupSize` equal to `0`, since the effective subgroup size is
    not known at pipeline creation time.
  * If the matrix will be used with a shader whose subgroup size is forced
    via [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md),
    or `VkShaderRequiredSubgroupSizeCreateInfoEXT` for shader objects,
    the application should query with `subgroupSize` equal to the
    required value.
  * Otherwise (the SPIR-V module version is less than 1.6, and the shader
    neither requests a specific subgroup size nor allows it to vary), the
    effective subgroup size is
    [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`subgroupSize`, and the
    application should query with that value.

### Valid Usage
  * 
    `scope` must equal `VK_SCOPE_SUBGROUP_KHR`
    or `VK_SCOPE_WORKGROUP_KHR`
  * 
    If the [[VkPhysicalDeviceCooperativeMatrix2FeaturesNV](VkPhysicalDeviceCooperativeMatrix2FeaturesNV.md)::`cooperativeMatrixWorkgroupScope`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-cooperativeMatrixWorkgroupScope)
    feature is not supported,
    `scope` must not equal `VK_SCOPE_WORKGROUP_KHR`
  * 
    If `subgroupSize` does not equal `0`, `subgroupSize` must be a
    power of two
  * 
    If `scope` is `VK_SCOPE_SUBGROUP_KHR`, `subgroupSize` does
    not equal `0`, and the
    [`subgroupSizeControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroupSizeControl) feature is
    supported, `subgroupSize` must be greater than or equal to
    [`minSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minSubgroupSize)
  * 
    If `scope` is `VK_SCOPE_SUBGROUP_KHR` and the
    [`subgroupSizeControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroupSizeControl) feature is
    supported, `subgroupSize` must be less than or equal to
    [`maxSubgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSubgroupSize)
  * 
    If `scope` is `VK_SCOPE_SUBGROUP_KHR`,
    the [`subgroupSizeControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroupSizeControl) feature
    is not supported,
    and `subgroupSize` does not equal `0`, `subgroupSize` must be
    equal to [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`subgroupSize`
  * 
    If scope is `VK_SCOPE_WORKGROUP_KHR`, `invocations` must be a
    power of two
  * 
    If scope is `VK_SCOPE_WORKGROUP_KHR`, and `subgroupSize` does
    not equal `0`, `invocations` must be a multiple of
    `subgroupSize`
  * 
    If `scope` is `VK_SCOPE_WORKGROUP_KHR`, `invocations` must
    be less than or equal to
    [`cooperativeMatrixWorkgroupScopeMaxWorkgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-cooperativeMatrixWorkgroupScopeMaxWorkgroupSize)
  * 
    If scope is not `VK_SCOPE_WORKGROUP_KHR`, `invocations` must be
    equal to `0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_COOPERATIVE_MATRIX_INFO_2_EXT`
*  `pNext` must be `NULL`
*  `scope` must be a valid `VkScopeKHR` value
*  If `flags` is not `0`, `flags` must be a valid combination of `VkCooperativeMatrixFlagBitsEXT` values

## See Also

reflink:VK_EXT_cooperative_matrix_maintenance1, tlink:VkCooperativeMatrixFlagsEXT, `VkScopeKHR`, [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixProperties2EXT](vkGetPhysicalDeviceCooperativeMatrixProperties2EXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceCooperativeMatrixInfo2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceCooperativeMatrix2FeaturesNV](VkPhysicalDeviceCooperativeMatrix2FeaturesNV.md), [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md), [VkPipelineShaderStageRequiredSubgroupSizeCreateInfo](VkPipelineShaderStageRequiredSubgroupSizeCreateInfo.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixProperties2EXT](vkGetPhysicalDeviceCooperativeMatrixProperties2EXT.md).
