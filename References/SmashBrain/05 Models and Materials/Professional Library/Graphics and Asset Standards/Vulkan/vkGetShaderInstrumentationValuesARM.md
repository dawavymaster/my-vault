---
title: "vkGetShaderInstrumentationValuesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkGetShaderInstrumentationValuesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetShaderInstrumentationValuesARM - Retrieve shader instrumentation data

## C Specification

Data can be retrieved from an instrumentation object in units of metric
blocks.
The size of each metric block in bytes is
$`sizeof`(`VkShaderInstrumentationMetricDataHeaderARM`) {plus}
`sizeof`(uint64_t) {times}
[VkPhysicalDeviceShaderInstrumentationPropertiesARM](VkPhysicalDeviceShaderInstrumentationPropertiesARM.md)::`numMetrics`$.

To retrieve metric blocks from an instrumentation object, call:

```c
VkResult vkGetShaderInstrumentationValuesARM(
    VkDevice                                    device,
    VkShaderInstrumentationARM                  instrumentation,
    uint32_t*                                   pMetricBlockCount,
    void*                                       pMetricValues,
    VkShaderInstrumentationValuesFlagsARM       flags);
```

## Parameters

  * `device` is the logical device that was used to capture shader
    instrumentation data.
  * `instrumentation` is the shader instrumentation object to retrieve
    values from.
  * `pMetricBlockCount` is a pointer to an integer related to the number
    of metric blocks available or queried.
  * `pMetricValues` is either `NULL` or a pointer to an
    application-allocated buffer where the results will be written.
  * `flags` is reserved for future use.

## Description

If `pMetricValues` is `NULL`, then the number of metric blocks available
is returned in `pMetricBlockCount`.
Otherwise, `pMetricBlockCount` must point to a variable set by the
application to the number of elements in the `pMetricValues` array, and
on return the variable is overwritten with the number of metric blocks
actually written to `pMetricValues`.
If `pMetricBlockCount` is less than the number of metric blocks
available, at most `pMetricBlockCount` elements will be written, and
`VK_INCOMPLETE` will be returned instead of `VK_SUCCESS`, to
indicate that not all the available metric blocks were returned.

Metrics are written to `pMetricValues` as a tightly packed array of
metric blocks, where each block consists of a
`VkShaderInstrumentationMetricDataHeaderARM` header followed by
[VkPhysicalDeviceShaderInstrumentationPropertiesARM](VkPhysicalDeviceShaderInstrumentationPropertiesARM.md)::`numMetrics`
unsigned 64-bit values.
The order of the metrics matches the order in which they are enumerated by
[vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM](vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM.md).

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `instrumentation` must be a valid `VkShaderInstrumentationARM` handle
*  `pMetricBlockCount` must be a valid pointer to a `uint32_t` value
*  `flags` must be `0`
*  `instrumentation` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ARM_shader_instrumentation, `VkDevice`, `VkShaderInstrumentationARM`, tlink:VkShaderInstrumentationValuesFlagsARM

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetShaderInstrumentationValuesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceShaderInstrumentationPropertiesARM](VkPhysicalDeviceShaderInstrumentationPropertiesARM.md), [VkResult](VkResult.md), [vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM](vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM.md).
