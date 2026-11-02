---
title: "VkShaderInstrumentationMetricDescriptionARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkShaderInstrumentationMetricDescriptionARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkShaderInstrumentationMetricDescriptionARM - Structure specifying shader instrumentation metric properties

## C Specification

The `VkShaderInstrumentationMetricDescriptionARM` structure is defined
as:

```c
typedef struct VkShaderInstrumentationMetricDescriptionARM {
    VkStructureType    sType;
    void*              pNext;
    char               name[VK_MAX_DESCRIPTION_SIZE];
    char               description[VK_MAX_DESCRIPTION_SIZE];
} VkShaderInstrumentationMetricDescriptionARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `name` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a short human
    readable name for this shader instrumentation metric.
  * `description` is an array of `VK_MAX_DESCRIPTION_SIZE` `char`
    containing a null-terminated UTF-8 string which is a human readable
    description for this shader instrumentation metric.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SHADER_INSTRUMENTATION_METRIC_DESCRIPTION_ARM`
*  `pNext` must be `NULL`
*  `name` must be a null-terminated UTF-8 string whose length is less than or equal to `VK_MAX_DESCRIPTION_SIZE`
*  `description` must be a null-terminated UTF-8 string whose length is less than or equal to `VK_MAX_DESCRIPTION_SIZE`

## See Also

reflink:VK_ARM_shader_instrumentation, [VkStructureType](VkStructureType.md), [vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM](vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkShaderInstrumentationMetricDescriptionARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM](vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM.md).
