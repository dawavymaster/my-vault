---
title: "VkCustomResolveCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkCustomResolveCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCustomResolveCreateInfoEXT - Structure specifying format info for custom resolves

## C Specification

The `VkCustomResolveCreateInfoEXT` structure is defined as:

```c
typedef struct VkCustomResolveCreateInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           customResolve;
    uint32_t           colorAttachmentCount;
    const VkFormat*    pColorAttachmentFormats;
    VkFormat           depthAttachmentFormat;
    VkFormat           stencilAttachmentFormat;
} VkCustomResolveCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `customResolve` indicates whether this pipeline will be used for a
    resolve operation.
  * `colorAttachmentCount` is the number of entries in
    `pColorAttachmentFormats`.
  * `pColorAttachmentFormats` is a pointer to an array of [VkFormat](VkFormat.md)
    values defining the format of color resolve attachments used in custom
    resolves in the same render pass.
  * `depthAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the depth resolve attachment used in custom resolves in the
    same render pass.
  * `stencilAttachmentFormat` is a [VkFormat](VkFormat.md) value defining the
    format of the stencil resolve attachment used in custom resolves in the
    same render pass.

## Description

If the `pNext` chain includes this structure for one of:

  * a [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) for a pipeline created without a
    `VkRenderPass`
  * a [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) for a secondary command buffer
    within a render pass instance begun with [vkCmdBeginRendering](vkCmdBeginRendering.md).

it specifies the formats used in custom resolves within the same render
pass.
It also specifies that the corresponding object will be used in a render
pass which contains a custom resolve operation.

If the `pNext` chain includes this structure for a
[VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md) for a fragment shader object, it only specifies
that the fragment shader will be used in a custom resolve operation.

If a graphics pipeline is created with a valid `VkRenderPass`,
parameters of this structure are ignored.

If `customResolve` is `VK_FALSE`, the pipeline can only be used
outside the custom resolve section.
If `customResolve` is `VK_TRUE`, the pipeline can only be used
inside the custom resolve section.

When a dynamic render pass instance contains a custom resolve operation
and the [`dynamicRenderingUnusedAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingUnusedAttachments) feature is not enabled
, all pipelines used to draw in such a render pass must include this
structure and have identical format information in it.
When a dynamic render pass does not contain a custom resolve operation
and the [`dynamicRenderingUnusedAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingUnusedAttachments) feature is not enabled
, all pipelines used to draw in such a render pass must not include this
structure.

If the [`dynamicRenderingUnusedAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingUnusedAttachments) feature is enabled, then when this
structure is not included in the `pNext` chain for
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), `customResolve` is `VK_FALSE`,
`colorAttachmentCount` is `0`, and `depthAttachmentFormat` and
`stencilAttachmentFormat` are `VK_FORMAT_UNDEFINED`.

If `depthAttachmentFormat`, `stencilAttachmentFormat`, or any
element of `pColorAttachmentFormats` is `VK_FORMAT_UNDEFINED`, it
indicates that the corresponding attachment is unused within the resolve
portion of the render pass.
Valid formats indicate that an attachment can be used - but it is still
valid to set the attachment to `NULL` when beginning rendering.

When passed as a `pNext` member to a [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md) struct
for use with fragment density maps, the `colorAttachmentCount`,
`pColorAttachmentFormats`, `depthAttachmentFormat`, and
`stencilAttachmentFormat` members of this struct are ignored.
When not passed as a `pNext` member, `customResolve` is
`VK_FALSE`.

### Valid Usage
  * 
    `colorAttachmentCount` must be less than or equal to
    [`maxColorAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxColorAttachments)
  * 
    If `depthAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format that includes a depth component
  * 
    If `depthAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format with [potential format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If any element of `pColorAttachmentFormats` is not
    `VK_FORMAT_UNDEFINED`, it must be a format with
    [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
    , or `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV` if the
    [`linearColorAttachment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-linearColorAttachment) feature
    is enabled
  * 
    If `stencilAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format that includes a stencil aspect
  * 
    If `stencilAttachmentFormat` is not `VK_FORMAT_UNDEFINED`, it
    must be a format with [potential format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) that include
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `depthAttachmentFormat` is not `VK_FORMAT_UNDEFINED` and
    `stencilAttachmentFormat` is not `VK_FORMAT_UNDEFINED`,
    `depthAttachmentFormat` must equal `stencilAttachmentFormat`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CUSTOM_RESOLVE_CREATE_INFO_EXT`

### Structure Chaining
Extends the structures::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md)

## See Also

reflink:VK_EXT_custom_resolve, reflink:VK_KHR_dynamic_rendering, reflink:VK_VERSION_1_3, `VkBool32`, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCustomResolveCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkFormat](VkFormat.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), [VkStructureType](VkStructureType.md), [vkCmdBeginRendering](vkCmdBeginRendering.md).
