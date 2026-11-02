---
title: "VkRenderPassSubpassFeedbackCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassSubpassFeedbackCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassSubpassFeedbackCreateInfoEXT - Request for feedback about the creation of subpass

## C Specification

Feedback about the creation of a subpass can be obtained by including a
`VkRenderPassSubpassFeedbackCreateInfoEXT` structure in the `pNext`
chain of [VkSubpassDescription2](VkSubpassDescription2.md).
The `VkRenderPassSubpassFeedbackCreateInfoEXT` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4 and `VK_KHR_dynamic_rendering_local_read`. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassSubpassFeedbackCreateInfoEXT {
    VkStructureType                        sType;
    const void*                            pNext;
    VkRenderPassSubpassFeedbackInfoEXT*    pSubpassFeedback;
} VkRenderPassSubpassFeedbackCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pSubpassFeedback` is a pointer to a
    `VkRenderPassSubpassFeedbackInfoEXT` structure in which feedback is
    returned.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_SUBPASS_FEEDBACK_CREATE_INFO_EXT`
*  `pSubpassFeedback` must be a valid pointer to a `VkRenderPassSubpassFeedbackInfoEXT` structure

### Structure Chaining
Extends the structure::
  * [VkSubpassDescription2](VkSubpassDescription2.md)

## See Also

reflink:VK_EXT_subpass_merge_feedback, [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkRenderPassCreationControlEXT](VkRenderPassCreationControlEXT.md), `VkRenderPassSubpassFeedbackInfoEXT`, [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md), [vkCreateRenderPass2](vkCreateRenderPass2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassSubpassFeedbackCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkRenderPassCreationControlEXT](VkRenderPassCreationControlEXT.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md), [vkCreateRenderPass2](vkCreateRenderPass2.md).
