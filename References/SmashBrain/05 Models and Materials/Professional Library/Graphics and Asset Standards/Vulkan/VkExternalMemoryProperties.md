---
title: "VkExternalMemoryProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkExternalMemoryProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkExternalMemoryProperties - Structure specifying external memory handle type capabilities

## C Specification

The `VkExternalMemoryProperties` structure is defined as:

```c
typedef struct VkExternalMemoryProperties {
    VkExternalMemoryFeatureFlags       externalMemoryFeatures;
    VkExternalMemoryHandleTypeFlags    exportFromImportedHandleTypes;
    VkExternalMemoryHandleTypeFlags    compatibleHandleTypes;
} VkExternalMemoryProperties;
```

```c
typedef VkExternalMemoryProperties VkExternalMemoryPropertiesKHR;

```

## Members

  * `externalMemoryFeatures` is a bitmask of
    [VkExternalMemoryFeatureFlagBits](VkExternalMemoryFeatureFlagBits.md) specifying the features of
    `handleType`.
  * `exportFromImportedHandleTypes` is a bitmask of
    [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) specifying which types of
    imported handle `handleType` can be exported from.
  * `compatibleHandleTypes` is a bitmask of
    [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) specifying handle types which
    can be specified at the same time as `handleType` when creating an
    image compatible with external memory.

## Description

`compatibleHandleTypes` must include at least `handleType`.
Inclusion of a handle type in `compatibleHandleTypes` does not imply the
values returned in [VkImageFormatProperties2](VkImageFormatProperties2.md) will be the same when
[VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md)::`handleType` is set to
that type.
The application is responsible for querying the capabilities of all handle
types intended for concurrent use in a single image and intersecting them to
obtain the compatible set of capabilities.

## See Also

reflink:VK_KHR_external_memory_capabilities, reflink:VK_VERSION_1_1, `VkExternalBufferProperties`, `VkExternalImageFormatProperties`, tlink:VkExternalMemoryFeatureFlags, tlink:VkExternalMemoryHandleTypeFlags, `VkExternalTensorPropertiesARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExternalMemoryProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalMemoryFeatureFlagBits](VkExternalMemoryFeatureFlagBits.md), [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md).
