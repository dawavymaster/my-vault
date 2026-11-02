---
title: "VkPhysicalDeviceGpaPropertiesAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceGpaPropertiesAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceGpaPropertiesAMD - Structure describing GPU performance API properties for a physical device

## C Specification

The `VkPhysicalDeviceGpaPropertiesAMD` structure is defined as:

```c
typedef struct VkPhysicalDeviceGpaPropertiesAMD {
    VkStructureType                          sType;
    void*                                    pNext;
    VkPhysicalDeviceGpaPropertiesFlagsAMD    flags;
    VkDeviceSize                             maxSqttSeBufferSize;
    uint32_t                                 shaderEngineCount;
    uint32_t                                 perfBlockCount;
    VkGpaPerfBlockPropertiesAMD*             pPerfBlocks;
} VkPhysicalDeviceGpaPropertiesAMD;
```

## Members

The members of the `VkPhysicalDeviceGpaPropertiesAMD` structure describe
the following:

## Description

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `maxSqttSeBufferSize` is the SQTT buffer size per engine.
  * `shaderEngineCount` is the number of shader engines.
  * `perfBlockCount` is the number of entries in `pPerfBlocks`.
  * `pPerfBlocks` is a pointer to an array of
    [VkGpaPerfBlockPropertiesAMD](VkGpaPerfBlockPropertiesAMD.md) structures containing the available
    performance blocks.

If the `VkPhysicalDeviceGpaPropertiesAMD` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

Note that, as opposed to other physical device property structures,
`VkPhysicalDeviceGpaPropertiesAMD` needs
`vkGetPhysicalDeviceProperties2` to be called twice to obtain the
`pPerfBlocks` array, similar to an enumeration function.
If `pPerfBlocks` is `NULL`, then the number of performance blocks is
returned in `perfBlockCount`.
Otherwise, `perfBlockCount` must be set by the application to the
number of elements in the `pPerfBlocks` array, and on return the
variable is overwritten with the number of elements actually written to
`pPerfBlocks`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_GPA_PROPERTIES_AMD`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_AMD_gpa_interface, `VkDeviceSize`, [VkGpaPerfBlockPropertiesAMD](VkGpaPerfBlockPropertiesAMD.md), tlink:VkPhysicalDeviceGpaPropertiesFlagsAMD, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceGpaPropertiesAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGpaPerfBlockPropertiesAMD](VkGpaPerfBlockPropertiesAMD.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
