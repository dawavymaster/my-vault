---
title: "VkPresentTimeGOOGLE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentTimeGOOGLE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentTimeGOOGLE - The earliest time an image should be presented

## C Specification

The `VkPresentTimeGOOGLE` structure is defined as:

```c
typedef struct VkPresentTimeGOOGLE {
    uint32_t    presentID;
    uint64_t    desiredPresentTime;
} VkPresentTimeGOOGLE;
```

## Members

  * `presentID` is an application-provided identification value, that
    can be used with the results of
    [vkGetPastPresentationTimingGOOGLE](vkGetPastPresentationTimingGOOGLE.md), in order to uniquely identify
    this present.
    In order to be useful to the application, it should be unique within
    some period of time that is meaningful to the application.
  * `desiredPresentTime` specifies that the image given should not be
    displayed to the user any earlier than this time.
    `desiredPresentTime` is a time in nanoseconds, relative to a
    monotonically-increasing clock (e.g. `CLOCK_MONOTONIC` (see
    clock_gettime(2)) on Android and Linux).
    A value of zero specifies that the presentation engine may display the
    image at any time.
    This is useful when the application desires to provide `presentID`,

## Description

    but does not need a specific `desiredPresentTime`.

## See Also

reflink:VK_GOOGLE_display_timing, [VkPresentTimesInfoGOOGLE](VkPresentTimesInfoGOOGLE.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentTimeGOOGLE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentTimesInfoGOOGLE](VkPresentTimesInfoGOOGLE.md), [vkGetPastPresentationTimingGOOGLE](vkGetPastPresentationTimingGOOGLE.md).
