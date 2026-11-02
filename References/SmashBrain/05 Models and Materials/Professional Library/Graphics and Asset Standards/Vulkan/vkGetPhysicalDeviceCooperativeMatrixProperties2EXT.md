---
title: "vkGetPhysicalDeviceCooperativeMatrixProperties2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceCooperativeMatrixProperties2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceCooperativeMatrixProperties2EXT - Returns properties describing what cooperative matrix types are supported

## C Specification

To enumerate the supported cooperative matrix types and operations, call:

```c
VkResult vkGetPhysicalDeviceCooperativeMatrixProperties2EXT(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceCooperativeMatrixInfo2EXT* pCooperativeMatrixInfo,
    uint32_t*                                   pPropertyCount,
    VkCooperativeMatrixProperties2EXT*          pProperties);
```

## Parameters

  * `physicalDevice` is the physical device.
  * `pCooperativeMatrixInfo` is a pointer to a
    [VkPhysicalDeviceCooperativeMatrixInfo2EXT](VkPhysicalDeviceCooperativeMatrixInfo2EXT.md) structure describing
    which cooperative matrix properties to query.
  * `pPropertyCount` is a pointer to an integer related to the number of
    cooperative matrix properties available or queried.
  * `pProperties` is either `NULL` or a pointer to an array of
    [VkCooperativeMatrixProperties2EXT](VkCooperativeMatrixProperties2EXT.md) structures.

## Description

If `pProperties` is `NULL`, then the number of cooperative matrix
properties available is returned in `pPropertyCount`.
Otherwise, `pPropertyCount` must point to a variable set by the
application to the number of elements in the `pProperties` array, and on
return the variable is overwritten with the number of structures actually
written to `pProperties`.
If `pPropertyCount` is less than the number of cooperative matrix
properties available, at most `pPropertyCount` structures will be
written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available cooperative matrix
properties were returned.

The implementation must not return `pPropertyCount` equal to `0` for
the following parameters, when
[VkPhysicalDeviceCooperativeMatrixInfo2EXT](VkPhysicalDeviceCooperativeMatrixInfo2EXT.md)::`flags` does not
contain `VK_COOPERATIVE_MATRIX_SATURATING_ACCUMULATION_BIT_EXT`:

  * `scope` equals `VK_SCOPE_SUBGROUP_KHR` and `subgroupSize` is
    `0`
  * `scope` equals `VK_SCOPE_SUBGROUP_KHR` and `subgroupSize` is
    equal to [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`subgroupSize`
  * if the [[VkPhysicalDeviceCooperativeMatrix2FeaturesNV](VkPhysicalDeviceCooperativeMatrix2FeaturesNV.md)::`cooperativeMatrixWorkgroupScope`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-cooperativeMatrixWorkgroupScope)
    feature is supported: `scope` equals `VK_SCOPE_WORKGROUP_KHR`,
    `invocations` is any power of two between
    [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`subgroupSize` and
    [`cooperativeMatrixWorkgroupScopeMaxWorkgroupSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-cooperativeMatrixWorkgroupScopeMaxWorkgroupSize) inclusive, and
    `subgroupSize` is either `0` or equal to
    [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md)::`subgroupSize`

For each of the above required parameters, at least one property must be
returned for each of the following combinations of component types:

  * `AType` and `BType` are `VK_COMPONENT_TYPE_FLOAT16_KHR`,
    `CType` and `ResultType` are either both
    `VK_COMPONENT_TYPE_FLOAT16_KHR` or both
    `VK_COMPONENT_TYPE_FLOAT32_KHR`
  * `AType` and `BType` are `VK_COMPONENT_TYPE_UINT8_KHR`,
    `CType` and `ResultType` are either both
    `VK_COMPONENT_TYPE_UINT32_KHR` or both
    `VK_COMPONENT_TYPE_SINT32_KHR`
  * `AType` and `BType` are `VK_COMPONENT_TYPE_SINT8_KHR`,
    `CType` and `ResultType` are `VK_COMPONENT_TYPE_SINT32_KHR`

### Valid Usage
  * 
    The
    [`cooperativeMatrixProperties2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-cooperativeMatrixProperties2EXT)
    feature must be supported by `physicalDevice`

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pCooperativeMatrixInfo` must be a valid pointer to a valid [VkPhysicalDeviceCooperativeMatrixInfo2EXT](VkPhysicalDeviceCooperativeMatrixInfo2EXT.md) structure
*  `pPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPropertyCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pPropertyCount` [VkCooperativeMatrixProperties2EXT](VkCooperativeMatrixProperties2EXT.md) structures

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

reflink:VK_EXT_cooperative_matrix_maintenance1, [VkCooperativeMatrixProperties2EXT](VkCooperativeMatrixProperties2EXT.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceCooperativeMatrixInfo2EXT](VkPhysicalDeviceCooperativeMatrixInfo2EXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceCooperativeMatrixProperties2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCooperativeMatrixProperties2EXT](VkCooperativeMatrixProperties2EXT.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceCooperativeMatrix2FeaturesNV](VkPhysicalDeviceCooperativeMatrix2FeaturesNV.md), [VkPhysicalDeviceCooperativeMatrixInfo2EXT](VkPhysicalDeviceCooperativeMatrixInfo2EXT.md), [VkPhysicalDeviceSubgroupProperties](VkPhysicalDeviceSubgroupProperties.md), [VkResult](VkResult.md).
