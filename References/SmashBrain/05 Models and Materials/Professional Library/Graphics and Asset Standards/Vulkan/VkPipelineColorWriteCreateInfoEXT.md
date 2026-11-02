---
title: "VkPipelineColorWriteCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# VkPipelineColorWriteCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineColorWriteCreateInfoEXT - Structure specifying color write state of a newly created pipeline

## C Specification

The `VkPipelineColorWriteCreateInfoEXT` structure is defined as:

```c
typedef struct VkPipelineColorWriteCreateInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           attachmentCount;
    const VkBool32*    pColorWriteEnables;
} VkPipelineColorWriteCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `attachmentCount` is the number of `VkBool32` elements in
    `pColorWriteEnables`.
  * `pColorWriteEnables` is a pointer to an array of per target
    attachment boolean values specifying whether color writes are enabled
    for the given attachment.

## Description

When this structure is included in the `pNext` chain of
[VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md), it defines per-attachment color
write state.
If this structure is not included in the `pNext` chain, it is equivalent
to specifying this structure with `attachmentCount` equal to the
`attachmentCount` member of [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md),
and `pColorWriteEnables` pointing to an array of as many `VK_TRUE`
values.

If the [`colorWriteEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-colorWriteEnable) feature is not
enabled, all `VkBool32` elements in the `pColorWriteEnables`
array must be `VK_TRUE`.

Color Write Enable interacts with the [Color
Write Mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#framebuffer-color-write-mask) as follows:

  * If `colorWriteEnable` is `VK_TRUE`, writes to the attachment are
    determined by the `colorWriteMask`.
  * If `colorWriteEnable` is `VK_FALSE`, the `colorWriteMask` is
    ignored and writes to all components of the attachment are disabled.
    This is equivalent to specifying a `colorWriteMask` of 0.

### Valid Usage
  * 
    If the [`colorWriteEnable`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-colorWriteEnable) feature is
    not enabled, all elements of `pColorWriteEnables` must be
    `VK_TRUE`
  * 
    If the pipeline is being created with
    `VK_DYNAMIC_STATE_COLOR_BLEND_ADVANCED_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_ENABLE_EXT`,
    `VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT`, or
    `VK_DYNAMIC_STATE_COLOR_WRITE_MASK_EXT` dynamic states not set,
    `attachmentCount` must be equal to the `attachmentCount` member
    of the [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md) structure specified
    during pipeline creation
  * 
    `attachmentCount` must be less than or equal to
    [`maxColorAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxColorAttachments)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_COLOR_WRITE_CREATE_INFO_EXT`
*  If `attachmentCount` is not `0`, `pColorWriteEnables` must be a valid pointer to an array of `attachmentCount` `VkBool32` values

### Structure Chaining
Extends the structure::
  * [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md)

## See Also

reflink:VK_EXT_color_write_enable, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineColorWriteCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineColorBlendStateCreateInfo](VkPipelineColorBlendStateCreateInfo.md), [VkStructureType](VkStructureType.md).
