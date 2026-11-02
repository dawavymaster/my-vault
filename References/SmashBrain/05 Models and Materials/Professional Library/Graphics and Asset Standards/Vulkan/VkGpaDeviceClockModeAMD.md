---
title: "VkGpaDeviceClockModeAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc"
license: "CC-BY-4.0"
---

# VkGpaDeviceClockModeAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGpaDeviceClockModeAMD - Enum providing the clock mode or query

## C Specification

Values which can be set in `VkGpaDeviceClockModeAMD` are:

```c
typedef enum VkGpaDeviceClockModeAMD {
    VK_GPA_DEVICE_CLOCK_MODE_DEFAULT_AMD = 0,
    VK_GPA_DEVICE_CLOCK_MODE_QUERY_AMD = 1,
    VK_GPA_DEVICE_CLOCK_MODE_PROFILING_AMD = 2,
    VK_GPA_DEVICE_CLOCK_MODE_MIN_MEMORY_AMD = 3,
    VK_GPA_DEVICE_CLOCK_MODE_MIN_ENGINE_AMD = 4,
    VK_GPA_DEVICE_CLOCK_MODE_PEAK_AMD = 5,
} VkGpaDeviceClockModeAMD;
```

## Description

  * `VK_GPA_DEVICE_CLOCK_MODE_DEFAULT_AMD` specifies that device clocks
    and other power settings are restored to their default values.
  * `VK_GPA_DEVICE_CLOCK_MODE_QUERY_AMD` specifies that the current
    clock values should be queried, with no new values set.
  * `VK_GPA_DEVICE_CLOCK_MODE_PROFILING_AMD` specifies that clocks are
    set to a constant amount which is known to be power and thermal
    sustainable.
    The engine/memory clock ratio will be kept the same as much as possible.
  * `VK_GPA_DEVICE_CLOCK_MODE_MIN_MEMORY_AMD` specifies that the memory
    clock is set to the lowest available level and the engine clock is set
    to a thermal and power sustainable level.
  * `VK_GPA_DEVICE_CLOCK_MODE_MIN_ENGINE_AMD` specifies that the engine
    clock is set to the lowest available level and the memory clock is set
    to a thermal and power sustainable level.
  * `VK_GPA_DEVICE_CLOCK_MODE_PEAK_AMD` specifies that the clocks are
    set to maximum when possible and fans set to maximum.
    Under power and thermal constraints device will clock down.

## See Also

reflink:VK_AMD_gpa_interface, [VkGpaDeviceClockModeInfoAMD](VkGpaDeviceClockModeInfoAMD.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGpaDeviceClockModeAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGpaDeviceClockModeInfoAMD](VkGpaDeviceClockModeInfoAMD.md).
