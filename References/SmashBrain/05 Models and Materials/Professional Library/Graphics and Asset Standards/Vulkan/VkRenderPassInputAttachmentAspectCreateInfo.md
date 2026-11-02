---
title: "VkRenderPassInputAttachmentAspectCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassInputAttachmentAspectCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkRenderPassInputAttachmentAspectCreateInfo - Structure specifying, for a given subpass/input attachment pair, which aspect can be read.

## C Specification

The `VkRenderPassInputAttachmentAspectCreateInfo` structure is defined
as:

WARNING: This functionality is superseded by Vulkan Version 1.2. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassInputAttachmentAspectCreateInfo {
    VkStructureType                            sType;
    const void*                                pNext;
    uint32_t                                   aspectReferenceCount;
    const VkInputAttachmentAspectReference*    pAspectReferences;
} VkRenderPassInputAttachmentAspectCreateInfo;
```

```c
typedef VkRenderPassInputAttachmentAspectCreateInfo VkRenderPassInputAttachmentAspectCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `aspectReferenceCount` is the number of elements in the
    `pAspectReferences` array.
  * `pAspectReferences` is a pointer to an array of
    `aspectReferenceCount` [VkInputAttachmentAspectReference](VkInputAttachmentAspectReference.md)
    structures containing a mask describing which aspect(s) can be accessed
    for a given input attachment within a given subpass.

## Description

To specify which aspects of an input attachment can be read, add a
`VkRenderPassInputAttachmentAspectCreateInfo` structure to the
`pNext` chain of the [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) structure:

An application can access any aspect of an input attachment that does not
have a specified aspect mask in the `pAspectReferences` array.
Otherwise, an application must not access aspect(s) of an input attachment
other than those in its specified aspect mask.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_INPUT_ATTACHMENT_ASPECT_CREATE_INFO`
*  `pAspectReferences` must be a valid pointer to an array of `aspectReferenceCount` valid [VkInputAttachmentAspectReference](VkInputAttachmentAspectReference.md) structures
*  `aspectReferenceCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md)

## See Also

reflink:VK_KHR_maintenance2, reflink:VK_VERSION_1_1, [VkInputAttachmentAspectReference](VkInputAttachmentAspectReference.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassInputAttachmentAspectCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkInputAttachmentAspectReference](VkInputAttachmentAspectReference.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkStructureType](VkStructureType.md).
