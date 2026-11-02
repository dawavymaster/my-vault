---
title: "VkPhysicalDeviceShaderCorePropertiesAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceShaderCorePropertiesAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceShaderCorePropertiesAMD - Structure describing shader core properties that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceShaderCorePropertiesAMD` structure is defined as:

```c
typedef struct VkPhysicalDeviceShaderCorePropertiesAMD {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           shaderEngineCount;
    uint32_t           shaderArraysPerEngineCount;
    uint32_t           computeUnitsPerShaderArray;
    uint32_t           simdPerComputeUnit;
    uint32_t           wavefrontsPerSimd;
    uint32_t           wavefrontSize;
    uint32_t           sgprsPerSimd;
    uint32_t           minSgprAllocation;
    uint32_t           maxSgprAllocation;
    uint32_t           sgprAllocationGranularity;
    uint32_t           vgprsPerSimd;
    uint32_t           minVgprAllocation;
    uint32_t           maxVgprAllocation;
    uint32_t           vgprAllocationGranularity;
} VkPhysicalDeviceShaderCorePropertiesAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `shaderEngineCount` is an unsigned
    integer value indicating the number of shader engines found inside the
    shader core of the physical device.
  *  `shaderArraysPerEngineCount`
    is an unsigned integer value indicating the number of shader arrays
    inside a shader engine.
    Each shader array has its own scan converter, set of compute units, and
    a render back end (color and depth attachments).
    Shader arrays within a shader engine share shader processor input (wave
    launcher) and shader export (export buffer) units.
    Currently, a shader engine can have one or two shader arrays.
  *  `computeUnitsPerShaderArray`
    is an unsigned integer value indicating the physical number of compute
    units within a shader array.
    The active number of compute units in a shader array may be lower.
    A compute unit houses a set of SIMDs along with a sequencer module and a
    local data store.
  *  `simdPerComputeUnit` is an unsigned
    integer value indicating the number of SIMDs inside a compute unit.
    Each SIMD processes a single instruction at a time.
  *  `wavefrontSize` is an unsigned integer
    value indicating the maximum size of a subgroup.
  *  `sgprsPerSimd` is an unsigned integer value
    indicating the number of physical Scalar General-Purpose Registers
    (SGPRs) per SIMD.
  *  `minSgprAllocation` is an unsigned
    integer value indicating the minimum number of SGPRs allocated for a
    wave.
  *  `maxSgprAllocation` is an unsigned
    integer value indicating the maximum number of SGPRs allocated for a
    wave.
  *  `sgprAllocationGranularity` is
    an unsigned integer value indicating the granularity of SGPR allocation
    for a wave.
  *  `vgprsPerSimd` is an unsigned integer value
    indicating the number of physical Vector General-Purpose Registers
    (VGPRs) per SIMD.
  *  `minVgprAllocation` is an unsigned
    integer value indicating the minimum number of VGPRs allocated for a
    wave.
  *  `maxVgprAllocation` is an unsigned
    integer value indicating the maximum number of VGPRs allocated for a
    wave.
  *  `vgprAllocationGranularity` is
    an unsigned integer value indicating the granularity of VGPR allocation
    for a wave.

## Description

If the `VkPhysicalDeviceShaderCorePropertiesAMD` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SHADER_CORE_PROPERTIES_AMD`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_AMD_shader_core_properties, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceShaderCorePropertiesAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
