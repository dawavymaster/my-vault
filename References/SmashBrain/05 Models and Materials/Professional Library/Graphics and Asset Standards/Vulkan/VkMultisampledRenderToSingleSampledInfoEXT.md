---
title: "VkMultisampledRenderToSingleSampledInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkMultisampledRenderToSingleSampledInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMultisampledRenderToSingleSampledInfoEXT - Structure containing info for multisampled rendering to single-sampled attachments in a subpass

## C Specification

If the `pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md)
or [VkRenderingInfo](VkRenderingInfo.md)
includes a `VkMultisampledRenderToSingleSampledInfoEXT` structure, then
that structure describes how multisampled rendering is performed on single
sampled attachments in that subpass.

The `VkMultisampledRenderToSingleSampledInfoEXT` structure is defined
as:

```c
typedef struct VkMultisampledRenderToSingleSampledInfoEXT {
    VkStructureType          sType;
    const void*              pNext;
    VkBool32                 multisampledRenderToSingleSampledEnable;
    VkSampleCountFlagBits    rasterizationSamples;
} VkMultisampledRenderToSingleSampledInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `multisampledRenderToSingleSampledEnable` controls whether
    multisampled rendering to single-sampled attachments is performed as
    described [below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#multisampled-render-to-single-sampled).
  * `rasterizationSamples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) specifying
    the number of samples used in rasterization.

## Description

### Valid Usage
  * 
    The value of `rasterizationSamples` must not be
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    If added to the `pNext` chain of [VkRenderingInfo](VkRenderingInfo.md), each
    `imageView` member of any element of
    [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments`,
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`, or
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment` that is not
    dlink:VK_NULL_HANDLE must have a format that supports the sample count
    specified in `rasterizationSamples`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_INFO_EXT`
*  `rasterizationSamples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value

### Structure Chaining
Extends the structures::
  * [VkRenderingInfo](VkRenderingInfo.md)
  * [VkSubpassDescription2](VkSubpassDescription2.md)

## See Also

reflink:VK_EXT_multisampled_render_to_single_sampled, `VkBool32`, [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMultisampledRenderToSingleSampledInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderingInfo](VkRenderingInfo.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md).
