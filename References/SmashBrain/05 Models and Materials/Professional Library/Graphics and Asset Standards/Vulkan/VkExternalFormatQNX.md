---
title: "VkExternalFormatQNX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkExternalFormatQNX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExternalFormatQNX - Structure containing a QNX Screen buffer external format

## C Specification

To create an image with a
[QNX Screen external
format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-screen-buffer-external-formats), add a `VkExternalFormatQNX` structure in the `pNext` chain
of [VkImageCreateInfo](VkImageCreateInfo.md).
`VkExternalFormatQNX` is defined as:

```c
typedef struct VkExternalFormatQNX {
    VkStructureType    sType;
    void*              pNext;
    uint64_t           externalFormat;
} VkExternalFormatQNX;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `externalFormat` is an implementation-defined identifier for the
    external format.

## Description

If `externalFormat` is zero, the effect is as if the
`VkExternalFormatQNX` structure was not present.
Otherwise, the `image` will have the specified external format.

### Valid Usage
  * 
    `externalFormat` must be `0` or a value returned in the
    `externalFormat` member of [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md)
    by an earlier call to `vkGetScreenBufferPropertiesQNX`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXTERNAL_FORMAT_QNX`

### Structure Chaining
Extends the structures::
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)

## See Also

reflink:VK_QNX_external_memory_screen_buffer, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExternalFormatQNX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md), [VkStructureType](VkStructureType.md).
