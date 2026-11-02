---
title: "VkValidationFeaturesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkValidationFeaturesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkValidationFeaturesEXT - Specify validation features to enable or disable for a Vulkan instance

## C Specification

When creating a Vulkan instance for which you wish to enable or disable
specific validation features, add a `VkValidationFeaturesEXT` structure
to the `pNext` chain of the [VkInstanceCreateInfo](VkInstanceCreateInfo.md) structure,
specifying the features to be enabled or disabled.

```c
typedef struct VkValidationFeaturesEXT {
    VkStructureType                         sType;
    const void*                             pNext;
    uint32_t                                enabledValidationFeatureCount;
    const VkValidationFeatureEnableEXT*     pEnabledValidationFeatures;
    uint32_t                                disabledValidationFeatureCount;
    const VkValidationFeatureDisableEXT*    pDisabledValidationFeatures;
} VkValidationFeaturesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `enabledValidationFeatureCount` is the number of features to enable.
  * `pEnabledValidationFeatures` is a pointer to an array of
    [VkValidationFeatureEnableEXT](VkValidationFeatureEnableEXT.md) values specifying the validation
    features to be enabled.
  * `disabledValidationFeatureCount` is the number of features to
    disable.
  * `pDisabledValidationFeatures` is a pointer to an array of
    [VkValidationFeatureDisableEXT](VkValidationFeatureDisableEXT.md) values specifying the validation
    features to be disabled.

## Description

### Valid Usage
  * 
    If the `pEnabledValidationFeatures` array contains
    `VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_RESERVE_BINDING_SLOT_EXT`,
    then it must also contain
    `VK_VALIDATION_FEATURE_ENABLE_GPU_ASSISTED_EXT` or
    `VK_VALIDATION_FEATURE_ENABLE_DEBUG_PRINTF_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VALIDATION_FEATURES_EXT`
*  If `enabledValidationFeatureCount` is not `0`, `pEnabledValidationFeatures` must be a valid pointer to an array of `enabledValidationFeatureCount` valid [VkValidationFeatureEnableEXT](VkValidationFeatureEnableEXT.md) values
*  If `disabledValidationFeatureCount` is not `0`, `pDisabledValidationFeatures` must be a valid pointer to an array of `disabledValidationFeatureCount` valid [VkValidationFeatureDisableEXT](VkValidationFeatureDisableEXT.md) values

### Structure Chaining
Extends the structures::
  * [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md)
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * [VkInstanceCreateInfo](VkInstanceCreateInfo.md)
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)
  * [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)
  * [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md)
  * [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)

## See Also

reflink:VK_EXT_validation_features, [VkStructureType](VkStructureType.md), [VkValidationFeatureDisableEXT](VkValidationFeatureDisableEXT.md), [VkValidationFeatureEnableEXT](VkValidationFeatureEnableEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkValidationFeaturesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineCreateInfo](VkComputePipelineCreateInfo.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkInstanceCreateInfo](VkInstanceCreateInfo.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkShaderCreateInfoEXT](VkShaderCreateInfoEXT.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkStructureType](VkStructureType.md), [VkValidationFeatureDisableEXT](VkValidationFeatureDisableEXT.md), [VkValidationFeatureEnableEXT](VkValidationFeatureEnableEXT.md).
