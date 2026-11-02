---
title: "VkTextureLODGatherFormatPropertiesAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkTextureLODGatherFormatPropertiesAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTextureLODGatherFormatPropertiesAMD - Structure informing whether or not texture gather bias/LOD functionality is supported for a given image format and a given physical device.

## C Specification

To determine if texture gather functions that take explicit LOD and/or bias
argument values can be used with a given image format, add a
`VkTextureLODGatherFormatPropertiesAMD` structure to the `pNext`
chain of the [VkImageFormatProperties2](VkImageFormatProperties2.md) structure in a call to
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).

The `VkTextureLODGatherFormatPropertiesAMD` structure is defined as:

```c
typedef struct VkTextureLODGatherFormatPropertiesAMD {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           supportsTextureGatherLODBiasAMD;
} VkTextureLODGatherFormatPropertiesAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `supportsTextureGatherLODBiasAMD` tells if the image format can be
    used with texture gather bias/LOD functions, as introduced by the
    ``VK_AMD_texture_gather_bias_lod`` extension.
    This field is set by the implementation.
    An application-specified value is ignored.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TEXTURE_LOD_GATHER_FORMAT_PROPERTIES_AMD`

### Structure Chaining
Extends the structure::
  * [VkImageFormatProperties2](VkImageFormatProperties2.md)

## See Also

reflink:VK_AMD_texture_gather_bias_lod, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTextureLODGatherFormatPropertiesAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
