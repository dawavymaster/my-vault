---
title: "VkPhysicalDevicePushConstantBankPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDevicePushConstantBankPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDevicePushConstantBankPropertiesNV - Structure describing push constant bank properties

## C Specification

The `VkPhysicalDevicePushConstantBankPropertiesNV` structure is defined
as:

```c
typedef struct VkPhysicalDevicePushConstantBankPropertiesNV {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxGraphicsPushConstantBanks;
    uint32_t           maxComputePushConstantBanks;
    uint32_t           maxGraphicsPushDataBanks;
    uint32_t           maxComputePushDataBanks;
} VkPhysicalDevicePushConstantBankPropertiesNV;
```

## Members

This structure describes the following implementation-dependent limits:

## Description

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `maxGraphicsPushConstantBanks` indicates the maximum number of push
    constant banks supported for graphics pipelines when used with
    non-descriptor heap scenarios.
  * `maxComputePushConstantBanks` indicates the maximum number of push
    constant banks supported for compute pipelines when used with
    non-descriptor heap scenarios.
  * `maxGraphicsPushDataBanks` indicates the maximum number of push data
    banks supported for graphics pipelines when using descriptor heaps.
  * `maxComputePushDataBanks` indicates the maximum number of push data
    banks supported for compute pipelines when using descriptor heaps.

If the `VkPhysicalDevicePushConstantBankPropertiesNV` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

**NOTE**
The number of banks available for descriptor heap usage
(`maxGraphicsPushDataBanks` and `maxComputePushDataBanks`) is equal
or greater than the number of banks available for non-descriptor heap usage
(`maxGraphicsPushConstantBanks` and `maxComputePushConstantBanks`).

For graphics shaders, both descriptor heap and non-descriptor heap limits
are greater than 1.
For compute shaders, the number of banks is greater than or equal to 1.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_PUSH_CONSTANT_BANK_PROPERTIES_NV`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_NV_push_constant_bank, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDevicePushConstantBankPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
