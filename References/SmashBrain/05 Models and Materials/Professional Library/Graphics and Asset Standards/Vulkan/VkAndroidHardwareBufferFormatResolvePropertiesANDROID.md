---
title: "VkAndroidHardwareBufferFormatResolvePropertiesANDROID"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkAndroidHardwareBufferFormatResolvePropertiesANDROID

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAndroidHardwareBufferFormatResolvePropertiesANDROID - Structure defining properties of resolves using an external format

## C Specification

The `VkAndroidHardwareBufferFormatResolvePropertiesANDROID` structure is
defined as:

```c
typedef struct VkAndroidHardwareBufferFormatResolvePropertiesANDROID {
    VkStructureType    sType;
    void*              pNext;
    VkFormat           colorAttachmentFormat;
} VkAndroidHardwareBufferFormatResolvePropertiesANDROID;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `colorAttachmentFormat` is a [VkFormat](VkFormat.md) specifying the format of
    color attachment images that must be used for color attachments when
    resolving to the specified external format.
    If the implementation supports external format resolves for the
    specified external format, this value will be a color format supporting
    the `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` in
    [VkFormatProperties](VkFormatProperties.md)::`optimalTilingFeatures` as returned by
    `vkGetPhysicalDeviceFormatProperties` with `format` equal to
    `colorAttachmentFormat`.
    If external format resolves are not supported, this value will be
    `VK_FORMAT_UNDEFINED`.

## Description

Any Android hardware buffer created with the `GRALLOC_USAGE_HW_RENDER`
flag must be renderable in some way in Vulkan, either:

  * [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md)::`format` must
    be a format that supports `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
    or `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT` in
    [VkFormatProperties](VkFormatProperties.md)::`optimalTilingFeatures`; or
  * `colorAttachmentFormat` must be a format that supports
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` in
    [VkFormatProperties](VkFormatProperties.md)::`optimalTilingFeatures`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ANDROID_HARDWARE_BUFFER_FORMAT_RESOLVE_PROPERTIES_ANDROID`

### Structure Chaining
Extends the structure::
  * `VkAndroidHardwareBufferPropertiesANDROID`

## See Also

reflink:VK_ANDROID_external_format_resolve, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAndroidHardwareBufferFormatResolvePropertiesANDROID).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkFormat](VkFormat.md), [VkFormatProperties](VkFormatProperties.md), [VkStructureType](VkStructureType.md).
