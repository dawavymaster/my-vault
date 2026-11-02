---
title: "VkSubpassDescriptionDepthStencilResolve"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkSubpassDescriptionDepthStencilResolve

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSubpassDescriptionDepthStencilResolve - Structure specifying depth/stencil resolve operations for a subpass

## C Specification

The `VkSubpassDescriptionDepthStencilResolve` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkSubpassDescriptionDepthStencilResolve {
    VkStructureType                  sType;
    const void*                      pNext;
    VkResolveModeFlagBits            depthResolveMode;
    VkResolveModeFlagBits            stencilResolveMode;
    const VkAttachmentReference2*    pDepthStencilResolveAttachment;
} VkSubpassDescriptionDepthStencilResolve;
```

```c
typedef VkSubpassDescriptionDepthStencilResolve VkSubpassDescriptionDepthStencilResolveKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `depthResolveMode` is a [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value describing
    the depth resolve mode.
  * `stencilResolveMode` is a [VkResolveModeFlagBits](VkResolveModeFlagBits.md) value
    describing the stencil resolve mode.
  * `pDepthStencilResolveAttachment` is `NULL` or a pointer to a
    [VkAttachmentReference2](VkAttachmentReference2.md) structure defining the depth/stencil
    resolve attachment for this subpass and its layout.

## Description

If the `pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md) includes a
`VkSubpassDescriptionDepthStencilResolve` structure, then that structure
describes [multisample resolve operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-resolve-operations)
for the depth/stencil attachment in a subpass.
If this structure is not included in the `pNext` chain of
[VkSubpassDescription2](VkSubpassDescription2.md), or if it is and either
`pDepthStencilResolveAttachment` is `NULL` or its attachment index is
`VK_ATTACHMENT_UNUSED`, it indicates that no depth/stencil resolve
attachment will be used in the subpass.

### Valid Usage
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED`, `pDepthStencilAttachment`
    must not be `NULL` or have the value `VK_ATTACHMENT_UNUSED`
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED`, `pDepthStencilAttachment`
    must not have a sample count of `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED`,
    `pDepthStencilResolveAttachment` must have a sample count of
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED` then it must have an image format
    whose [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) contain
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED` and [VkFormat](VkFormat.md) of
    `pDepthStencilResolveAttachment` has a depth component, then the
    [VkFormat](VkFormat.md) of `pDepthStencilAttachment` must have a depth
    component with the same number of bits and [numeric format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat)
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED`, and [VkFormat](VkFormat.md) of
    `pDepthStencilResolveAttachment` has a stencil component, then the
    [VkFormat](VkFormat.md) of `pDepthStencilAttachment` must have a stencil
    component with the same number of bits and [numeric format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat)
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED`, `depthResolveMode` and
    `stencilResolveMode` must not both be `VK_RESOLVE_MODE_NONE`
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED` and the [VkFormat](VkFormat.md) of
    `pDepthStencilResolveAttachment` has a depth component, then the
    value of `depthResolveMode` must be one of the bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedDepthResolveModes`
    or `VK_RESOLVE_MODE_NONE`
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED` and the [VkFormat](VkFormat.md) of
    `pDepthStencilResolveAttachment` has a stencil component, then the
    value of `stencilResolveMode` must be one of the bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedStencilResolveModes`
    or `VK_RESOLVE_MODE_NONE`
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED`, the [VkFormat](VkFormat.md) of
    `pDepthStencilResolveAttachment` has both depth and stencil
    components,
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolve`
    is `VK_FALSE`, and
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolveNone`
    is `VK_FALSE`, then the values of `depthResolveMode` and
    `stencilResolveMode` must be identical
  * 
    If `pDepthStencilResolveAttachment` is not `NULL` and does not have
    the value `VK_ATTACHMENT_UNUSED`, the [VkFormat](VkFormat.md) of
    `pDepthStencilResolveAttachment` has both depth and stencil
    components,
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolve`
    is `VK_FALSE` and
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolveNone`
    is `VK_TRUE`, then the values of `depthResolveMode` and
    `stencilResolveMode` must be identical or one of them must be
    `VK_RESOLVE_MODE_NONE`
  * 
    If the `pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md) includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure, the
    `multisampledRenderToSingleSampledEnable` field is `VK_TRUE`,
    and `pDepthStencilAttachment` is not `NULL` and does not have the
    value `VK_ATTACHMENT_UNUSED`, `depthResolveMode` and
    `stencilResolveMode` must not both be `VK_RESOLVE_MODE_NONE`
  * 
    If the `pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md) includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure whose
    `multisampledRenderToSingleSampledEnable` field is `VK_TRUE`,
    and `pDepthStencilAttachment` is not `NULL`, does not have the value
    `VK_ATTACHMENT_UNUSED`, and has a [VkFormat](VkFormat.md) that has a depth
    component, then the value of `depthResolveMode` must be one of the
    bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedDepthResolveModes`
    or `VK_RESOLVE_MODE_NONE`
  * 
    If the `pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md) includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure whose
    `multisampledRenderToSingleSampledEnable` field is `VK_TRUE`,
    and `pDepthStencilAttachment` is not `NULL`, does not have the value
    `VK_ATTACHMENT_UNUSED`, and has a [VkFormat](VkFormat.md) with a stencil
    component, then the value of `stencilResolveMode` must be one of
    the bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedStencilResolveModes`
    or `VK_RESOLVE_MODE_NONE`
  * 
    If the `pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md) includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure whose
    `multisampledRenderToSingleSampledEnable` field is `VK_TRUE`,
    `pDepthStencilAttachment` is not `NULL`, does not have the value
    `VK_ATTACHMENT_UNUSED`, and has a [VkFormat](VkFormat.md) with both depth and
    stencil components, and both
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolve`
    and
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolveNone`
    are `VK_FALSE`, then the values of `depthResolveMode` and
    `stencilResolveMode` must be identical
  * 
    If the `pNext` chain of [VkSubpassDescription2](VkSubpassDescription2.md) includes a
    [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md) structure whose
    `multisampledRenderToSingleSampledEnable` field is `VK_TRUE`,
    `pDepthStencilAttachment` is not `NULL`, does not have the value
    `VK_ATTACHMENT_UNUSED`, and has a [VkFormat](VkFormat.md) with both depth and
    stencil components,
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolve`
    is `VK_FALSE`, and
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolveNone`
    is `VK_TRUE`, then the values of `depthResolveMode` and
    `stencilResolveMode` must be identical or one of them must be
    `VK_RESOLVE_MODE_NONE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SUBPASS_DESCRIPTION_DEPTH_STENCIL_RESOLVE`
*  If `pDepthStencilResolveAttachment` is not `NULL`, `pDepthStencilResolveAttachment` must be a valid pointer to a valid [VkAttachmentReference2](VkAttachmentReference2.md) structure

### Structure Chaining
Extends the structure::
  * [VkSubpassDescription2](VkSubpassDescription2.md)

## See Also

reflink:VK_KHR_depth_stencil_resolve, reflink:VK_VERSION_1_2, [VkAttachmentReference2](VkAttachmentReference2.md), [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassDescriptionDepthStencilResolve).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentReference2](VkAttachmentReference2.md), [VkFormat](VkFormat.md), [VkMultisampledRenderToSingleSampledInfoEXT](VkMultisampledRenderToSingleSampledInfoEXT.md), [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md), [VkResolveModeFlagBits](VkResolveModeFlagBits.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md).
