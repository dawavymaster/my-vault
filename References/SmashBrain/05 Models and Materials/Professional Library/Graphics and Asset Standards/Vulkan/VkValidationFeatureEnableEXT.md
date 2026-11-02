---
title: "VkValidationFeatureEnableEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkValidationFeatureEnableEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkValidationFeatureEnableEXT - Specify validation features to enable

## C Specification

Possible values of elements of the
[VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)::`pEnabledValidationFeatures` array,
specifying validation features to be enabled, are:

```c
typedef enum VkValidationFeatureEnableEXT {
    VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_EXT = 0,
    VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_RESERVE_BINDING_SLOT_EXT = 1,
    VK_VALIDATION_FEATURE_ENABLE_BEST_PRACTICES_EXT = 2,
    VK_VALIDATION_FEATURE_ENABLE_DEBUG_PRINTF_EXT = 3,
    VK_VALIDATION_FEATURE_ENABLE_SYNCHRONIZATION_VALIDATION_EXT = 4,
} VkValidationFeatureEnableEXT;
```

## Description

  * `VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_EXT` specifies that
    GPU-assisted validation is enabled.
    Activating this feature instruments shader programs to generate
    additional diagnostic data.
    This feature is disabled by default.
  * `VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_RESERVE_BINDING_SLOT_EXT`
    specifies that the validation layers reserve a descriptor set binding
    slot for their own use.
    The layer reports a value for
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxBoundDescriptorSets` that is one
    less than the value reported by the device.
    If the device supports the binding of only one descriptor set, the
    validation layer does not perform GPU-assisted validation.
    This feature is disabled by default.
  * `VK_VALIDATION_FEATURE_ENABLE_BEST_PRACTICES_EXT` specifies that
    Vulkan best-practices validation is enabled.
    Activating this feature enables the output of warnings related to common
    misuse of the API, but which are not explicitly prohibited by the
    specification.
    This feature is disabled by default.
  * `VK_VALIDATION_FEATURE_ENABLE_DEBUG_PRINTF_EXT` specifies that the
    layers will process `debugPrintfEXT` operations in shaders and send
    the resulting output to the debug callback.
    This feature is disabled by default.
  * `VK_VALIDATION_FEATURE_ENABLE_SYNCHRONIZATION_VALIDATION_EXT`
    specifies that Vulkan synchronization validation is enabled.
    This feature reports resource access conflicts due to missing or
    incorrect synchronization operations between actions (Draw, Copy,
    Dispatch, Blit) reading or writing the same regions of memory.
    This feature is disabled by default.

## See Also

reflink:VK_EXT_validation_features, [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkValidationFeatureEnableEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md).
