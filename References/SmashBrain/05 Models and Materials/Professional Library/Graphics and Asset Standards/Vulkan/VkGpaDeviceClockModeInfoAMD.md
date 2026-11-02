---
title: "VkGpaDeviceClockModeInfoAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc"
license: "CC-BY-4.0"
---

# VkGpaDeviceClockModeInfoAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/gpa_interface.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGpaDeviceClockModeInfoAMD - Structure containing returned clock ratios or clock mode to set

## C Specification

The `VkGpaDeviceClockModeInfoAMD` structure is defined as:

```c
typedef struct VkGpaDeviceClockModeInfoAMD {
    VkStructureType            sType;
    const void*                pNext;
    VkGpaDeviceClockModeAMD    clockMode;
    float                      memoryClockRatioToPeak;
    float                      engineClockRatioToPeak;
} VkGpaDeviceClockModeInfoAMD;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `clockMode` is a enum:VkGpaDeviceClockModeAMD value specifying which
    clock mode to set, or whether to query the current clocks.
  * `memoryClockRatioToPeak` is the returned ratio of the current memory
    clock to the maximum memory clock, if `clockMode` is
    `VK_GPA_DEVICE_CLOCK_MODE_QUERY_AMD`.
  * `engineClockRatioToPeak` is the returned ratio of the current engine
    clock to the maximum engine clock, if `clockMode` is
    `VK_GPA_DEVICE_CLOCK_MODE_QUERY_AMD`.

## Description

If `clockMode` is `VK_GPA_DEVICE_CLOCK_MODE_QUERY_AMD`,
`memoryClockRatioToPeak` and `engineClockRatioToPeak` are filled
with the ratios of their current values to their maximums respectively,
otherwise they are left unchanged.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GPA_DEVICE_CLOCK_MODE_INFO_AMD`
*  `pNext` must be `NULL`
*  `clockMode` must be a valid [VkGpaDeviceClockModeAMD](VkGpaDeviceClockModeAMD.md) value

## See Also

reflink:VK_AMD_gpa_interface, [VkGpaDeviceClockModeAMD](VkGpaDeviceClockModeAMD.md), [VkStructureType](VkStructureType.md), `vkSetGpaDeviceClockModeAMD`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGpaDeviceClockModeInfoAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGpaDeviceClockModeAMD](VkGpaDeviceClockModeAMD.md), [VkStructureType](VkStructureType.md).
