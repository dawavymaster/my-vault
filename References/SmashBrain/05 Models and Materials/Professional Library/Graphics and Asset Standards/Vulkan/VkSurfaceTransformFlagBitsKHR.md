---
title: "VkSurfaceTransformFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSurfaceTransformFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSurfaceTransformFlagBitsKHR - Presentation transforms supported on a device

## C Specification

Bits which may be set in
[VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`supportedTransforms` indicating the
presentation transforms supported for the surface on the specified device,
and possible values of
[VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`currentTransform` indicating the
surface's current transform relative to the presentation engine's natural
orientation, are:

```c
typedef enum VkSurfaceTransformFlagBitsKHR {
    VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR = 0x00000001,
    VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR = 0x00000002,
    VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR = 0x00000004,
    VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR = 0x00000008,
    VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_BIT_KHR = 0x00000010,
    VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_ROTATE_90_BIT_KHR = 0x00000020,
    VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_ROTATE_180_BIT_KHR = 0x00000040,
    VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_ROTATE_270_BIT_KHR = 0x00000080,
    VK_SURFACE_TRANSFORM_INHERIT_BIT_KHR = 0x00000100,
} VkSurfaceTransformFlagBitsKHR;
```

## Description

  * `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` specifies that image content
    is presented without being transformed.
  * `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR` specifies that image
    content is rotated 90 degrees clockwise.
  * `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR` specifies that image
    content is rotated 180 degrees clockwise.
  * `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR` specifies that image
    content is rotated 270 degrees clockwise.
  * `VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_BIT_KHR` specifies that
    image content is mirrored horizontally.
  * `VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_ROTATE_90_BIT_KHR` specifies
    that image content is mirrored horizontally, then rotated 90 degrees
    clockwise.
  * `VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_ROTATE_180_BIT_KHR`
    specifies that image content is mirrored horizontally, then rotated 180
    degrees clockwise.
  * `VK_SURFACE_TRANSFORM_HORIZONTAL_MIRROR_ROTATE_270_BIT_KHR`
    specifies that image content is mirrored horizontally, then rotated 270
    degrees clockwise.
  * `VK_SURFACE_TRANSFORM_INHERIT_BIT_KHR` specifies that the
    presentation transform is not specified, and is instead determined by
    platform-specific considerations and mechanisms outside Vulkan.

## See Also

reflink:VK_KHR_surface, [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md), [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md), `VkSurfaceCapabilities2EXT`, [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), tlink:VkSurfaceTransformFlagsKHR, [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSurfaceTransformFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceRenderPassTransformInfoQCOM](VkCommandBufferInheritanceRenderPassTransformInfoQCOM.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md), [VkRenderPassTransformBeginInfoQCOM](VkRenderPassTransformBeginInfoQCOM.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md).
