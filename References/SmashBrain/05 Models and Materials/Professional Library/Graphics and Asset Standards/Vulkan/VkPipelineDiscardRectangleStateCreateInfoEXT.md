---
title: "VkPipelineDiscardRectangleStateCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# VkPipelineDiscardRectangleStateCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineDiscardRectangleStateCreateInfoEXT - Structure specifying discard rectangle

## C Specification

The `VkPipelineDiscardRectangleStateCreateInfoEXT` structure is defined
as:

```c
typedef struct VkPipelineDiscardRectangleStateCreateInfoEXT {
    VkStructureType                                  sType;
    const void*                                      pNext;
    VkPipelineDiscardRectangleStateCreateFlagsEXT    flags;
    VkDiscardRectangleModeEXT                        discardRectangleMode;
    uint32_t                                         discardRectangleCount;
    const VkRect2D*                                  pDiscardRectangles;
} VkPipelineDiscardRectangleStateCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `discardRectangleMode` is a `VkDiscardRectangleModeEXT` value
    determining whether the discard rectangle test is inclusive or
    exclusive.
  * `discardRectangleCount` is the number of discard rectangles to use.
  * `pDiscardRectangles` is a pointer to an array of `VkRect2D`
    structures defining discard rectangles.

## Description

If the `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT` dynamic state is enabled
for a pipeline, the `pDiscardRectangles` member is ignored.
If the `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_ENABLE_EXT` dynamic state is
not enabled for the pipeline the presence of this structure in the
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) chain, and a `discardRectangleCount`
greater than zero, implicitly enables discard rectangles in the pipeline,
otherwise discard rectangles must be enabled or disabled by
[vkCmdSetDiscardRectangleEnableEXT](vkCmdSetDiscardRectangleEnableEXT.md).
If the `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_MODE_EXT` dynamic state is
enabled for the pipeline, the `discardRectangleMode` member is ignored,
and the discard rectangle mode must be set by
[vkCmdSetDiscardRectangleModeEXT](vkCmdSetDiscardRectangleModeEXT.md).

When this structure is included in the `pNext` chain of
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), it defines parameters of the discard
rectangle test.
If the `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT` dynamic state is not
enabled, and this structure is not included in the `pNext` chain, it is
equivalent to specifying this structure with a `discardRectangleCount`
of `0`.
If all `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT`,
`VK_DYNAMIC_STATE_DISCARD_RECTANGLE_ENABLE_EXT`, and
`VK_DYNAMIC_STATE_DISCARD_RECTANGLE_MODE_EXT` dynamic states are
enabled, the application can omit this structure from the `pNext` chain
of [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) and still use discard rectangles by
setting all state dynamically.
In this case [vkCmdSetDiscardRectangleEXT](vkCmdSetDiscardRectangleEXT.md) must be called to set the
discard rectangle for all indices $[0, `maxDiscardRectangles`)$
before drawing with discard rectangles enabled.
Individual discard rectangles can be made ineffective by setting their
`VkRect2D`::`extent`.width and `VkRect2D`::`extent`.height
to zero.

### Valid Usage
  * 
    `discardRectangleCount` must be less than or equal to
    `VkPhysicalDeviceDiscardRectanglePropertiesEXT`::`maxDiscardRectangles`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_DISCARD_RECTANGLE_STATE_CREATE_INFO_EXT`
*  `flags` must be `0`
*  `discardRectangleMode` must be a valid `VkDiscardRectangleModeEXT` value

### Structure Chaining
Extends the structure::
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_EXT_discard_rectangles, `VkDiscardRectangleModeEXT`, tlink:VkPipelineDiscardRectangleStateCreateFlagsEXT, `VkRect2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineDiscardRectangleStateCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCmdSetDiscardRectangleEXT](vkCmdSetDiscardRectangleEXT.md), [vkCmdSetDiscardRectangleEnableEXT](vkCmdSetDiscardRectangleEnableEXT.md), [vkCmdSetDiscardRectangleModeEXT](vkCmdSetDiscardRectangleModeEXT.md).
