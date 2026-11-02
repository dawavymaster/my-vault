---
title: "VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/features.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT - Structure describing the dynamic rendering unused attachment features that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT`
structure is defined as:

```c
typedef struct VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT {
    VkStructureType    sType;
    void*              pNext;
    VkBool32           dynamicRenderingUnusedAttachments;
} VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT;
```

## Members

This structure describes the following feature:

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * 
    `dynamicRenderingUnusedAttachments` indicates that the
    implementation supports binding graphics pipelines within a render pass
    instance where any pipeline
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats`
    element with a format other than `VK_FORMAT_UNDEFINED` is allowed
    with a corresponding [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments`
    element with an `imageView` equal to dlink:VK_NULL_HANDLE, or any
    pipeline
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`pColorAttachmentFormats`
    element with a `VK_FORMAT_UNDEFINED` format is allowed with a
    corresponding [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments` element
    with a non-dlink:VK_NULL_HANDLE `imageView`.
    Also a [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat`
    other than `VK_FORMAT_UNDEFINED` is allowed with a
    dlink:VK_NULL_HANDLE [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`, or a
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`depthAttachmentFormat` of
    `VK_FORMAT_UNDEFINED` is allowed with a non-dlink:VK_NULL_HANDLE
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`.
    Also a
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` other
    than `VK_FORMAT_UNDEFINED` is allowed with a dlink:VK_NULL_HANDLE
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`, or a
    [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md)::`stencilAttachmentFormat` of
    `VK_FORMAT_UNDEFINED` is allowed with a non-dlink:VK_NULL_HANDLE
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment`.
    Any writes to a [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments`,
    [VkRenderingInfo](VkRenderingInfo.md)::`pDepthAttachment`, or
    [VkRenderingInfo](VkRenderingInfo.md)::`pStencilAttachment` with
    dlink:VK_NULL_HANDLE are discarded.

## Description

If the `VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md) structure passed to
[vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md), it is filled in to indicate whether each
corresponding feature is supported.
If the application wishes to use a `VkDevice` with any features
described by `VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT`, it must add an instance of the structure,
with the desired feature members set to `VK_TRUE`, to the `pNext`
chain of [VkDeviceCreateInfo](VkDeviceCreateInfo.md) when creating the `VkDevice`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DYNAMIC_RENDERING_UNUSED_ATTACHMENTS_FEATURES_EXT`

### Structure Chaining
Extends the structures::
  * [VkDeviceCreateInfo](VkDeviceCreateInfo.md)
  * [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md)

## See Also

reflink:VK_EXT_dynamic_rendering_unused_attachments, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDynamicRenderingUnusedAttachmentsFeaturesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceCreateInfo](VkDeviceCreateInfo.md), [VkPhysicalDeviceFeatures2](VkPhysicalDeviceFeatures2.md), [VkPipelineRenderingCreateInfo](VkPipelineRenderingCreateInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFeatures2](vkGetPhysicalDeviceFeatures2.md).
