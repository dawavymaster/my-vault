---
title: "VkRenderPassSampleLocationsBeginInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderPassSampleLocationsBeginInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderPassSampleLocationsBeginInfoEXT - Structure specifying sample locations to use for the layout transition of custom sample locations compatible depth/stencil attachments

## C Specification

The image layout of the depth aspect of a depth/stencil attachment referring
to an image created with
`VK_IMAGE_CREATE_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT` is dependent
on the last sample locations used to render to the image subresource, thus
preserving the contents of such depth/stencil attachments across subpass
boundaries requires the application to specify these sample locations
whenever a layout transition of the attachment may occur.
This information can be provided by adding a
`VkRenderPassSampleLocationsBeginInfoEXT` structure to the `pNext`
chain of [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md).

The `VkRenderPassSampleLocationsBeginInfoEXT` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4 and `VK_KHR_dynamic_rendering_local_read`. See Legacy Functionality for more information.

```c
typedef struct VkRenderPassSampleLocationsBeginInfoEXT {
    VkStructureType                          sType;
    const void*                              pNext;
    uint32_t                                 attachmentInitialSampleLocationsCount;
    const VkAttachmentSampleLocationsEXT*    pAttachmentInitialSampleLocations;
    uint32_t                                 postSubpassSampleLocationsCount;
    const VkSubpassSampleLocationsEXT*       pPostSubpassSampleLocations;
} VkRenderPassSampleLocationsBeginInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `attachmentInitialSampleLocationsCount` is the number of elements in
    the `pAttachmentInitialSampleLocations` array.
  * `pAttachmentInitialSampleLocations` is a pointer to an array of
    `attachmentInitialSampleLocationsCount`
    [VkAttachmentSampleLocationsEXT](VkAttachmentSampleLocationsEXT.md) structures specifying the
    attachment indices and their corresponding sample location state.
    Each element of `pAttachmentInitialSampleLocations` can specify the
    sample location state to use in the automatic layout transition
    performed to transition a depth/stencil attachment from the initial
    layout of the attachment to the image layout specified for the
    attachment in the first subpass using it.
  * `postSubpassSampleLocationsCount` is the number of elements in the
    `pPostSubpassSampleLocations` array.
  * `pPostSubpassSampleLocations` is a pointer to an array of
    `postSubpassSampleLocationsCount` [VkSubpassSampleLocationsEXT](VkSubpassSampleLocationsEXT.md)
    structures specifying the subpass indices and their corresponding sample
    location state.
    Each element of `pPostSubpassSampleLocations` can specify the
    sample location state to use in the automatic layout transition
    performed to transition the depth/stencil attachment used by the
    specified subpass to the image layout specified in a dependent subpass
    or to the final layout of the attachment in case the specified subpass
    is the last subpass using that attachment.
    In addition, if
    [VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md)::`variableSampleLocations`
    is `VK_FALSE`, each element of `pPostSubpassSampleLocations`
    must specify the sample location state that matches the sample
    locations used by all pipelines that will be bound to a command buffer
    during the specified subpass.
    If `variableSampleLocations` is `VK_TRUE`, the sample locations
    used for rasterization do not depend on
    `pPostSubpassSampleLocations`.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDER_PASS_SAMPLE_LOCATIONS_BEGIN_INFO_EXT`
*  If `attachmentInitialSampleLocationsCount` is not `0`, `pAttachmentInitialSampleLocations` must be a valid pointer to an array of `attachmentInitialSampleLocationsCount` valid [VkAttachmentSampleLocationsEXT](VkAttachmentSampleLocationsEXT.md) structures
*  If `postSubpassSampleLocationsCount` is not `0`, `pPostSubpassSampleLocations` must be a valid pointer to an array of `postSubpassSampleLocationsCount` valid [VkSubpassSampleLocationsEXT](VkSubpassSampleLocationsEXT.md) structures

### Structure Chaining
Extends the structure::
  * [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md)

## See Also

reflink:VK_EXT_sample_locations, [VkAttachmentSampleLocationsEXT](VkAttachmentSampleLocationsEXT.md), [VkStructureType](VkStructureType.md), [VkSubpassSampleLocationsEXT](VkSubpassSampleLocationsEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderPassSampleLocationsBeginInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentSampleLocationsEXT](VkAttachmentSampleLocationsEXT.md), [VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md), [VkStructureType](VkStructureType.md), [VkSubpassSampleLocationsEXT](VkSubpassSampleLocationsEXT.md).
