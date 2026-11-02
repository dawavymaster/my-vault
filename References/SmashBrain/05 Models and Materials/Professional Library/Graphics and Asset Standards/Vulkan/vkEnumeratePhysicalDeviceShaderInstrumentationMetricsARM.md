---
title: "vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM - Returns properties describing what shader instrumentation metrics are supported

## C Specification

To enumerate the available shader instrumentation metrics, call:

```c
VkResult vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM(
    VkPhysicalDevice                            physicalDevice,
    uint32_t*                                   pDescriptionCount,
    VkShaderInstrumentationMetricDescriptionARM* pDescriptions);
```

## Parameters

  * `physicalDevice` is the physical device.
  * `pDescriptionCount` is a pointer to an integer related to the number
    of shader instrumentation metrics available or queried.
  * `pDescriptions` is either `NULL` or a pointer to an array of
    [VkShaderInstrumentationMetricDescriptionARM](VkShaderInstrumentationMetricDescriptionARM.md) structures.

## Description

If `pDescriptions` is `NULL`, then the number of shader instrumentation
metrics available is returned in `pDescriptionCount`.
Otherwise, `pDescriptionCount` must point to a variable set by the
application to the number of elements in the `pDescriptions` array, and
on return the variable is overwritten with the number of structures actually
written to `pDescriptions`.
If `pDescriptionCount` is less than the number of shader instrumentation
metrics available, at most `pDescriptionCount` structures will be
written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available shader
instrumentation metrics were returned.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pDescriptionCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pDescriptionCount` is not `0`, and `pDescriptions` is not `NULL`, `pDescriptions` must be a valid pointer to an array of `pDescriptionCount` [VkShaderInstrumentationMetricDescriptionARM](VkShaderInstrumentationMetricDescriptionARM.md) structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ARM_shader_instrumentation, [VkPhysicalDevice](VkPhysicalDevice.md), [VkShaderInstrumentationMetricDescriptionARM](VkShaderInstrumentationMetricDescriptionARM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkEnumeratePhysicalDeviceShaderInstrumentationMetricsARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [VkShaderInstrumentationMetricDescriptionARM](VkShaderInstrumentationMetricDescriptionARM.md).
