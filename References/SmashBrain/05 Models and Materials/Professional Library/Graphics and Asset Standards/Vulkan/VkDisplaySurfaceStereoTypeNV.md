---
title: "VkDisplaySurfaceStereoTypeNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkDisplaySurfaceStereoTypeNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDisplaySurfaceStereoTypeNV - 3D Stereo type

## C Specification

Possible values of
`VkDisplaySurfaceStereoCreateInfoNV`::`stereoType`, specifying the
type of 3D stereo presentation the display will be configured for, are:

```c
typedef enum VkDisplaySurfaceStereoTypeNV {
    VK_DISPLAY_SURFACE_STEREO_TYPE_NONE_NV = 0,
    VK_DISPLAY_SURFACE_STEREO_TYPE_ONBOARD_DIN_NV = 1,
    VK_DISPLAY_SURFACE_STEREO_TYPE_HDMI_3D_NV = 2,
    VK_DISPLAY_SURFACE_STEREO_TYPE_INBAND_DISPLAYPORT_NV = 3,
} VkDisplaySurfaceStereoTypeNV;
```

## Description

  * `VK_DISPLAY_SURFACE_STEREO_TYPE_NONE_NV` specifies no configuration
    for stereo presentation.
    This is the default behavior if `VkDisplaySurfaceStereoCreateInfoNV`
    is not provided.
  * `VK_DISPLAY_SURFACE_STEREO_TYPE_ONBOARD_DIN_NV` specifies
    configuration for glasses that connect via a DIN connector on the back
    of the graphics card.
  * `VK_DISPLAY_SURFACE_STEREO_TYPE_HDMI_3D_NV` specifies configuration
    for HDMI 3D compatible display devices with their own stereo emitters.
    This is also known as HDMI Frame Packed Stereo, where the left and right
    eye images are stacked into a single frame with a doubled pixel clock
    and refresh rate.
  * `VK_DISPLAY_SURFACE_STEREO_TYPE_INBAND_DISPLAYPORT_NV` specifies
    configuration for DisplayPort display devices with in-band stereo
    signaling and emitters.

## See Also

reflink:VK_NV_display_stereo, `VkDisplaySurfaceStereoCreateInfoNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDisplaySurfaceStereoTypeNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
