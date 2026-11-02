---
title: "VkExternalImageFormatPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkExternalImageFormatPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExternalImageFormatPropertiesNV - Structure specifying external image format properties

## C Specification

The `VkExternalImageFormatPropertiesNV` structure is defined as:

```c
typedef struct VkExternalImageFormatPropertiesNV {
    VkImageFormatProperties              imageFormatProperties;
    VkExternalMemoryFeatureFlagsNV       externalMemoryFeatures;
    VkExternalMemoryHandleTypeFlagsNV    exportFromImportedHandleTypes;
    VkExternalMemoryHandleTypeFlagsNV    compatibleHandleTypes;
} VkExternalImageFormatPropertiesNV;
```

## Members

  * `imageFormatProperties` will be filled in as when calling
    [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md), but the values returned
    may vary depending on the external handle type requested.
  * `externalMemoryFeatures` is a bitmask of
    `VkExternalMemoryFeatureFlagBitsNV`, indicating properties of the
    external memory handle type
    ([vkGetPhysicalDeviceExternalImageFormatPropertiesNV](vkGetPhysicalDeviceExternalImageFormatPropertiesNV.md)::`externalHandleType`)
    being queried, or 0 if the external memory handle type is 0.
  * `exportFromImportedHandleTypes` is a bitmask of
    `VkExternalMemoryHandleTypeFlagBitsNV` containing a bit set for
    every external handle type that may be used to create memory from which
    the handles of the type specified in
    [vkGetPhysicalDeviceExternalImageFormatPropertiesNV](vkGetPhysicalDeviceExternalImageFormatPropertiesNV.md)::`externalHandleType`
    can be exported, or 0 if the external memory handle type is 0.
  * `compatibleHandleTypes` is a bitmask of
    `VkExternalMemoryHandleTypeFlagBitsNV` containing a bit set for
    every external handle type that may be specified simultaneously with
    the handle type specified by
    [vkGetPhysicalDeviceExternalImageFormatPropertiesNV](vkGetPhysicalDeviceExternalImageFormatPropertiesNV.md)::`externalHandleType`
    when calling [vkAllocateMemory](vkAllocateMemory.md), or 0 if the external memory handle
    type is 0.
    `compatibleHandleTypes` will always contain
    [vkGetPhysicalDeviceExternalImageFormatPropertiesNV](vkGetPhysicalDeviceExternalImageFormatPropertiesNV.md)::`externalHandleType`.

## Description

## See Also

reflink:VK_NV_external_memory_capabilities, tlink:VkExternalMemoryFeatureFlagsNV, tlink:VkExternalMemoryHandleTypeFlagsNV, [VkImageFormatProperties](VkImageFormatProperties.md), [vkGetPhysicalDeviceExternalImageFormatPropertiesNV](vkGetPhysicalDeviceExternalImageFormatPropertiesNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExternalImageFormatPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageFormatProperties](VkImageFormatProperties.md), [vkAllocateMemory](vkAllocateMemory.md), [vkGetPhysicalDeviceExternalImageFormatPropertiesNV](vkGetPhysicalDeviceExternalImageFormatPropertiesNV.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md).
