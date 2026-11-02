---
title: "VkExternalMemoryFeatureFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkExternalMemoryFeatureFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkExternalMemoryFeatureFlagBits - Bitmask specifying features of an external memory handle type

## C Specification

Bits which may be set in
[VkExternalMemoryProperties](VkExternalMemoryProperties.md)::`externalMemoryFeatures`, specifying
features of an external memory handle type, are:

```c
typedef enum VkExternalMemoryFeatureFlagBits {
    VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT = 0x00000001,
    VK_EXTERNAL_MEMORY_FEATURE_EXPORTABLE_BIT = 0x00000002,
    VK_EXTERNAL_MEMORY_FEATURE_IMPORTABLE_BIT = 0x00000004,
  // Provided by VK_KHR_external_memory_capabilities
    VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT_KHR = VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT,
  // Provided by VK_KHR_external_memory_capabilities
    VK_EXTERNAL_MEMORY_FEATURE_EXPORTABLE_BIT_KHR = VK_EXTERNAL_MEMORY_FEATURE_EXPORTABLE_BIT,
  // Provided by VK_KHR_external_memory_capabilities
    VK_EXTERNAL_MEMORY_FEATURE_IMPORTABLE_BIT_KHR = VK_EXTERNAL_MEMORY_FEATURE_IMPORTABLE_BIT,
} VkExternalMemoryFeatureFlagBits;
```

```c
typedef VkExternalMemoryFeatureFlagBits VkExternalMemoryFeatureFlagBitsKHR;

```

## Description

  * `VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT` specifies that
tensors,
    images or buffers created with the specified parameters and handle type
    must use the mechanisms defined by [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md)
    and [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)
or [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md)
    to create (or import) a dedicated allocation for the
tensor,
    image or buffer.
  * `VK_EXTERNAL_MEMORY_FEATURE_EXPORTABLE_BIT` specifies that handles
    of this type can be exported from Vulkan memory objects.
  * `VK_EXTERNAL_MEMORY_FEATURE_IMPORTABLE_BIT` specifies that handles
    of this type can be imported as Vulkan memory objects.

Because their semantics in external APIs roughly align with that of an image
or buffer with a dedicated allocation in Vulkan, implementations are
required: to report `VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT` for
the following external handle types:

  * `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_BIT`
  * `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_KMT_BIT`
  * `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D12_RESOURCE_BIT`
  * `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    for images only
  * `VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX` for images
    only
  * `VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLTEXTURE_BIT_EXT`

Implementations must not report
`VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT` for buffers with
external handle type
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`.
Implementations must not report
`VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT` for buffers with
external handle type
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_SCREEN_BUFFER_BIT_QNX`.
Implementations must not report
`VK_EXTERNAL_MEMORY_FEATURE_DEDICATED_ONLY_BIT` for
tensors,
images or buffers with external handle type
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_ALLOCATION_BIT_EXT`, or
`VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_MAPPED_FOREIGN_MEMORY_BIT_EXT`.

## See Also

reflink:VK_KHR_external_memory_capabilities, reflink:VK_VERSION_1_1, tlink:VkExternalMemoryFeatureFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExternalMemoryFeatureFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalMemoryProperties](VkExternalMemoryProperties.md), [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md), [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md), [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md).
