---
title: "VkRenderPassCreationControlEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassCreationControlEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassCreationControlEXT - Control about the creation of render pass or subpass

## C Specification

A `VkRenderPassCreationControlEXT` structure can be included in the
`pNext` chain of [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md) or `pNext` chain of
[VkSubpassDescription2](VkSubpassDescription2.md).
The `VkRenderPassCreationControlEXT` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4 and `VK_KHR_dynamic_rendering_local_read`. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassCreationControlEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           disallowMerging;
} VkRenderPassCreationControlEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `disallowMerging` is a boolean value indicating whether subpass
    merging will be disabled.

## Description

If a `VkRenderPassCreationControlEXT` structure is included in the
`pNext` chain of [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md) and its value of
`disallowMerging` is `VK_TRUE`, the implementation will disable
subpass merging for the entire render pass.
If a `VkRenderPassCreationControlEXT` structure is included in the
`pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md) and its value of
`disallowMerging` is `VK_TRUE`, the implementation will disable
merging the described subpass with previous subpasses in the render pass.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_CREATION_CONTROL_EXT`

### Structure Chaining
Extends the structures::
  * [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md)
  * [VkSubpassDescription2](VkSubpassDescription2.md)

## See Also

reflink:VK_EXT_subpass_merge_feedback, `VkBool32`, [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md), [vkCreateRenderPass2](vkCreateRenderPass2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassCreationControlEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md), [vkCreateRenderPass2](vkCreateRenderPass2.md).
