---
title: "VkPhysicalDeviceSubgroupProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceSubgroupProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceSubgroupProperties - Structure describing subgroup support for an implementation

## C Specification

The `VkPhysicalDeviceSubgroupProperties` structure is defined as:

```c
typedef struct VkPhysicalDeviceSubgroupProperties {
    VkStructureType           sType;
    void*                     pNext;
    uint32_t                  subgroupSize;
    VkShaderStageFlags        supportedStages;
    VkSubgroupFeatureFlags    supportedOperations;
    VkBool32                  quadOperationsInAllStages;
} VkPhysicalDeviceSubgroupProperties;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-

  * [[{anchor-prefix}limits-subgroupSize]] `subgroupSize` is the default
    number of invocations in each subgroup.
    `subgroupSize` is at least 1 if any of the physical device's queues
    support `VK_QUEUE_GRAPHICS_BIT` or `VK_QUEUE_COMPUTE_BIT`.
    `subgroupSize` is a power-of-two.
  * [[{anchor-prefix}limits-subgroupSupportedStages]]
    `supportedStages` is a bitfield of [VkShaderStageFlagBits](VkShaderStageFlagBits.md)
    describing the shader stages that [group
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-group-operations) with [subgroup scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-scope-subgroup) are
    supported in.
    `supportedStages` will have the `VK_SHADER_STAGE_COMPUTE_BIT`
    bit set if any of the physical device's queues support
    `VK_QUEUE_COMPUTE_BIT`.
  * [[{anchor-prefix}limits-subgroupSupportedOperations]]
    `supportedOperations` is a bitmask of
    [VkSubgroupFeatureFlagBits](VkSubgroupFeatureFlagBits.md) specifying the sets of
    [group operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-group-operations) with
    [subgroup scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-scope-subgroup) supported on this device.
    `supportedOperations` will have the
    `VK_SUBGROUP_FEATURE_BASIC_BIT` bit set if any of the physical
    device's queues support `VK_QUEUE_GRAPHICS_BIT` or
    `VK_QUEUE_COMPUTE_BIT`.
  * [[{anchor-prefix}limits-subgroupQuadOperationsInAllStages]]
    `quadOperationsInAllStages` is a boolean specifying whether
    [quad group operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-quad-operations) are available in all
    stages, or are restricted to fragment and compute stages.

If the `VkPhysicalDeviceSubgroupProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

If `supportedOperations` includes [`VK_SUBGROUP_FEATURE_QUAD_BIT`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroup-quad),
or the [`shaderSubgroupUniformControlFlow`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderSubgroupUniformControlFlow) feature is enabled,
`subgroupSize` must be greater than or equal to 4.

If the [`shaderQuadControl`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderQuadControl) feature is
supported, `supportedOperations` must include [`VK_SUBGROUP_FEATURE_QUAD_BIT`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroup-quad).

If `VK_KHR_shader_subgroup_rotate` is supported, and the implementation
advertises support with a `VkExtensionProperties`::`specVersion`
greater than or equal to 2, and the [`shaderSubgroupRotate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderSubgroupRotate) feature is supported,
`VK_SUBGROUP_FEATURE_ROTATE_BIT` must be returned in
[VkPhysicalDeviceVulkan11Properties](VkPhysicalDeviceVulkan11Properties.md)::`subgroupSupportedOperations`
and
`VkPhysicalDeviceSubgroupProperties`::`supportedOperations`.
If `VK_KHR_shader_subgroup_rotate` is supported, and the implementation
advertises support with a `VkExtensionProperties`::`specVersion`
greater than or equal to 2, and the
[`shaderSubgroupRotateClustered`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderSubgroupRotateClustered) feature is supported,
`VK_SUBGROUP_FEATURE_ROTATE_CLUSTERED_BIT` must be returned in
[VkPhysicalDeviceVulkan11Properties](VkPhysicalDeviceVulkan11Properties.md)::`subgroupSupportedOperations`
and
`VkPhysicalDeviceSubgroupProperties`::`supportedOperations`.

If Vulkan 1.4 is supported, `VK_SUBGROUP_FEATURE_ROTATE_BIT` and
`VK_SUBGROUP_FEATURE_ROTATE_CLUSTERED_BIT` must be returned in
`VkPhysicalDeviceSubgroupProperties`::`supportedOperations` and
[VkPhysicalDeviceVulkan11Properties](VkPhysicalDeviceVulkan11Properties.md)::`subgroupSupportedOperations`.

**NOTE**
`VK_SUBGROUP_FEATURE_ROTATE_BIT` and
`VK_SUBGROUP_FEATURE_ROTATE_CLUSTERED_BIT` were added in version 2 of
the `VK_KHR_shader_subgroup_rotate` extension, after the initial
release, so there are implementations that do not advertise these bits.
Applications should use the [`shaderSubgroupRotate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderSubgroupRotate) and [`shaderSubgroupRotateClustered`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderSubgroupRotateClustered) features to determine and enable
support.
These bits are advertised here for consistency and for future dependencies.

If the [`shaderSubgroupPartitioned`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderSubgroupPartitioned) feature is supported,
`supportedOperations` must include [`VK_SUBGROUP_FEATURE_PARTITIONED_BIT_EXT`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-subgroup-partitioned).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SUBGROUP_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_VERSION_1_1, `VkBool32`, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), tlink:VkSubgroupFeatureFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceSubgroupProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPhysicalDeviceVulkan11Properties](VkPhysicalDeviceVulkan11Properties.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [VkSubgroupFeatureFlagBits](VkSubgroupFeatureFlagBits.md).
