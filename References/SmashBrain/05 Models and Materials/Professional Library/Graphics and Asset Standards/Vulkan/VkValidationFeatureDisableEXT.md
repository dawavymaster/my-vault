---
title: "VkValidationFeatureDisableEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkValidationFeatureDisableEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkValidationFeatureDisableEXT - Specify validation features to disable

## C Specification

Possible values of elements of the
[VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)::`pDisabledValidationFeatures` array,
specifying validation features to be disabled, are:

```c
typedef enum VkValidationFeatureDisableEXT {
    VK_VALIDATION_FEATURE_DISABLE_ALL_EXT = 0,
    VK_VALIDATION_FEATURE_DISABLE_SHADERS_EXT = 1,
    VK_VALIDATION_FEATURE_DISABLE_THREAD_SAFETY_EXT = 2,
    VK_VALIDATION_FEATURE_DISABLE_API_PARAMETERS_EXT = 3,
    VK_VALIDATION_FEATURE_DISABLE_OBJECT_LIFETIMES_EXT = 4,
    VK_VALIDATION_FEATURE_DISABLE_CORE_CHECKS_EXT = 5,
    VK_VALIDATION_FEATURE_DISABLE_UNIQUE_HANDLES_EXT = 6,
    VK_VALIDATION_FEATURE_DISABLE_SHADER_VALIDATION_CACHE_EXT = 7,
} VkValidationFeatureDisableEXT;
```

## Description

  * `VK_VALIDATION_FEATURE_DISABLE_ALL_EXT` specifies that all
    validation checks are disabled.
  * `VK_VALIDATION_FEATURE_DISABLE_SHADERS_EXT` specifies that shader
    validation, both runtime and standalone, is disabled.
    This validation occurs inside
    [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md) and
    [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md).
    This feature is enabled by default.
  * `VK_VALIDATION_FEATURE_DISABLE_THREAD_SAFETY_EXT` specifies that
    thread safety validation is disabled.
    This feature is enabled by default.
  * `VK_VALIDATION_FEATURE_DISABLE_API_PARAMETERS_EXT` specifies that
    stateless parameter validation is disabled.
    This feature is enabled by default.
  * `VK_VALIDATION_FEATURE_DISABLE_OBJECT_LIFETIMES_EXT` specifies that
    object lifetime validation is disabled.
    This feature is enabled by default.
  * `VK_VALIDATION_FEATURE_DISABLE_CORE_CHECKS_EXT` specifies that core
    validation checks are disabled.
    This feature is enabled by default.
    If this feature is disabled,
    `VK_VALIDATION_FEATURE_DISABLE_SHADERS_EXT` is implied.
  * `VK_VALIDATION_FEATURE_DISABLE_UNIQUE_HANDLES_EXT` specifies that
    protection against duplicate non-dispatchable object handles is
    disabled.
    This feature is enabled by default.
  * `VK_VALIDATION_FEATURE_DISABLE_SHADER_VALIDATION_CACHE_EXT`
    specifies that there will be no caching of shader validation results and
    every shader will be validated on every application execution.
    Shader validation caching is enabled by default.

## See Also

reflink:VK_EXT_validation_features, [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkValidationFeatureDisableEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md).
