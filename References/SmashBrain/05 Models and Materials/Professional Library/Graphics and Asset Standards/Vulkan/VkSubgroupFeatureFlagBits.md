---
title: "VkSubgroupFeatureFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkSubgroupFeatureFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubgroupFeatureFlagBits - Bitmask describing what group operations are supported with subgroup scope

## C Specification

Bits which can be set in
[VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`supportedOperations`
and
[VkPhysicalDeviceVulkan11Properties](VkPhysicalDeviceVulkan11Properties.md)::`subgroupSupportedOperations`
to specify supported [group operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-group-operations) with
[subgroup scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-scope-subgroup) are:

```c
typedef enum VkSubgroupFeatureFlagBits {
    VK_SUBGROUP_FEATURE_BASIC_BIT = 0x00000001,
    VK_SUBGROUP_FEATURE_VOTE_BIT = 0x00000002,
    VK_SUBGROUP_FEATURE_ARITHMETIC_BIT = 0x00000004,
    VK_SUBGROUP_FEATURE_BALLOT_BIT = 0x00000008,
    VK_SUBGROUP_FEATURE_SHUFFLE_BIT = 0x00000010,
    VK_SUBGROUP_FEATURE_SHUFFLE_RELATIVE_BIT = 0x00000020,
    VK_SUBGROUP_FEATURE_CLUSTERED_BIT = 0x00000040,
    VK_SUBGROUP_FEATURE_QUAD_BIT = 0x00000080,
  // Provided by VK_VERSION_1_4
    VK_SUBGROUP_FEATURE_ROTATE_BIT = 0x00000200,
  // Provided by VK_VERSION_1_4
    VK_SUBGROUP_FEATURE_ROTATE_CLUSTERED_BIT = 0x00000400,
  // Provided by VK_EXT_shader_subgroup_partitioned
    VK_SUBGROUP_FEATURE_PARTITIONED_BIT_EXT = 0x00000100,
  // Provided by VK_NV_shader_subgroup_partitioned
    VK_SUBGROUP_FEATURE_PARTITIONED_BIT_NV = VK_SUBGROUP_FEATURE_PARTITIONED_BIT_EXT,
  // Provided by VK_KHR_shader_subgroup_rotate
    VK_SUBGROUP_FEATURE_ROTATE_BIT_KHR = VK_SUBGROUP_FEATURE_ROTATE_BIT,
  // Provided by VK_KHR_shader_subgroup_rotate
    VK_SUBGROUP_FEATURE_ROTATE_CLUSTERED_BIT_KHR = VK_SUBGROUP_FEATURE_ROTATE_CLUSTERED_BIT,
} VkSubgroupFeatureFlagBits;
```

## Description

  *  `VK_SUBGROUP_FEATURE_BASIC_BIT`
    specifies the device will accept SPIR-V shader modules containing the
    `GroupNonUniform` capability.
  *  `VK_SUBGROUP_FEATURE_VOTE_BIT` specifies
    the device will accept SPIR-V shader modules containing the
    `GroupNonUniformVote` capability.
  * 
    `VK_SUBGROUP_FEATURE_ARITHMETIC_BIT` specifies the device will
    accept SPIR-V shader modules containing the
    `GroupNonUniformArithmetic` capability.
  *  `VK_SUBGROUP_FEATURE_BALLOT_BIT`
    specifies the device will accept SPIR-V shader modules containing the
    `GroupNonUniformBallot` capability.
  *  `VK_SUBGROUP_FEATURE_SHUFFLE_BIT`
    specifies the device will accept SPIR-V shader modules containing the
    `GroupNonUniformShuffle` capability.
  * 
    `VK_SUBGROUP_FEATURE_SHUFFLE_RELATIVE_BIT` specifies the device will
    accept SPIR-V shader modules containing the
    `GroupNonUniformShuffleRelative` capability.
  *  `VK_SUBGROUP_FEATURE_CLUSTERED_BIT`
    specifies the device will accept SPIR-V shader modules containing the
    `GroupNonUniformClustered` capability.
  *  `VK_SUBGROUP_FEATURE_QUAD_BIT` specifies
    the device will accept SPIR-V shader modules containing the
    `GroupNonUniformQuad` capability.
  * 
    `VK_SUBGROUP_FEATURE_PARTITIONED_BIT_EXT` specifies the device will
    accept SPIR-V shader modules containing the
    `GroupNonUniformPartitionedEXT` capability.
  *  `VK_SUBGROUP_FEATURE_ROTATE_BIT`
    specifies the device will accept SPIR-V shader modules containing the
    `GroupNonUniformRotateKHR` capability.
  * 
    `VK_SUBGROUP_FEATURE_ROTATE_CLUSTERED_BIT` specifies the device will
    accept SPIR-V shader modules that use the `ClusterSize` operand to
    `OpGroupNonUniformRotateKHR`.

## See Also

reflink:VK_VERSION_1_1, tlink:VkSubgroupFeatureFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubgroupFeatureFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md), [VkPhysicalDeviceVulkan11Properties](VkPhysicalDeviceVulkan11Properties.md).
