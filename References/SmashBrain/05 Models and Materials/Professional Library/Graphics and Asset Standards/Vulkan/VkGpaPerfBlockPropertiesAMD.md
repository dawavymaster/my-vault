---
title: "VkGpaPerfBlockPropertiesAMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkGpaPerfBlockPropertiesAMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGpaPerfBlockPropertiesAMD - Structure describing GPU performance API block properties for a physical device

## C Specification

The `VkGpaPerfBlockPropertiesAMD` structure is defined as:

```c
typedef struct VkGpaPerfBlockPropertiesAMD {
    VkGpaPerfBlockAMD                   blockType;
    VkGpaPerfBlockPropertiesFlagsAMD    flags;
    uint32_t                            instanceCount;
    uint32_t                            maxEventID;
    uint32_t                            maxGlobalOnlyCounters;
    uint32_t                            maxGlobalSharedCounters;
    uint32_t                            maxStreamingCounters;
} VkGpaPerfBlockPropertiesAMD;
```

## Members

The members of the `VkGpaPerfBlockPropertiesAMD` structure describe the
following:

## Description

  * `blockType` is a `VkGpaPerfBlockAMD` specifying the performance
    block type.
  * `flags` is reserved for future use.
  * `instanceCount` is the number of instances of this block that are
    available in the device.
  * `maxEventID` is the maximum event ID for this block.
  * `maxGlobalOnlyCounters` is the number of counters available only for
    global counters.
  * `maxGlobalSharedCounters` is the total counters available including
    state shared between global and streaming performance monitor counters.
  * `maxStreamingCounters` is the maximum number of counters available
    for streaming only.

If the `VkGpaPerfBlockPropertiesAMD` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `blockType` must be a valid `VkGpaPerfBlockAMD` value
*  `flags` must be `0`

## See Also

reflink:VK_AMD_gpa_interface, `VkGpaPerfBlockAMD`, tlink:VkGpaPerfBlockPropertiesFlagsAMD, [VkPhysicalDeviceGpaPropertiesAMD](VkPhysicalDeviceGpaPropertiesAMD.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGpaPerfBlockPropertiesAMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceGpaPropertiesAMD](VkPhysicalDeviceGpaPropertiesAMD.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md).
