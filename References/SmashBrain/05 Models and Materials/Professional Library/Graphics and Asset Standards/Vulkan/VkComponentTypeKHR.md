---
title: "VkComponentTypeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkComponentTypeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkComponentTypeKHR - Specify SPIR-V cooperative matrix component type

## C Specification

Possible values for `VkComponentTypeKHR` include:

```c
typedef enum VkComponentTypeKHR {
    VK_COMPONENT_TYPE_FLOAT16_KHR = 0,
    VK_COMPONENT_TYPE_FLOAT32_KHR = 1,
    VK_COMPONENT_TYPE_FLOAT64_KHR = 2,
    VK_COMPONENT_TYPE_SINT8_KHR = 3,
    VK_COMPONENT_TYPE_SINT16_KHR = 4,
    VK_COMPONENT_TYPE_SINT32_KHR = 5,
    VK_COMPONENT_TYPE_SINT64_KHR = 6,
    VK_COMPONENT_TYPE_UINT8_KHR = 7,
    VK_COMPONENT_TYPE_UINT16_KHR = 8,
    VK_COMPONENT_TYPE_UINT32_KHR = 9,
    VK_COMPONENT_TYPE_UINT64_KHR = 10,
  // Provided by VK_KHR_cooperative_matrix with VK_KHR_shader_bfloat16
    VK_COMPONENT_TYPE_BFLOAT16_KHR = 1000141000,
  // Provided by VK_NV_cooperative_vector
    VK_COMPONENT_TYPE_SINT8_PACKED_NV = 1000491000,
  // Provided by VK_NV_cooperative_vector
    VK_COMPONENT_TYPE_UINT8_PACKED_NV = 1000491001,
  // Provided by VK_KHR_cooperative_matrix with VK_EXT_shader_float8
    VK_COMPONENT_TYPE_FLOAT8_E4M3_EXT = 1000491002,
  // Provided by VK_KHR_cooperative_matrix with VK_EXT_shader_float8
    VK_COMPONENT_TYPE_FLOAT8_E5M2_EXT = 1000491003,
  // Provided by VK_KHR_cooperative_matrix with VK_EXT_shader_ocp_microscaling_types
    VK_COMPONENT_TYPE_FLOAT6_E2M3_EXT = 1000672000,
  // Provided by VK_KHR_cooperative_matrix with VK_EXT_shader_ocp_microscaling_types
    VK_COMPONENT_TYPE_FLOAT6_E3M2_EXT = 1000672001,
  // Provided by VK_KHR_cooperative_matrix with VK_EXT_shader_ocp_microscaling_types
    VK_COMPONENT_TYPE_FLOAT4_E2M1_EXT = 1000672002,
  // Provided by VK_KHR_cooperative_matrix with VK_EXT_shader_ocp_microscaling_types
    VK_COMPONENT_TYPE_FLOAT8_UNSIGNED_E8M0_EXT = 1000672003,
  // Provided by VK_KHR_cooperative_matrix with VK_EXT_shader_ocp_microscaling_types
    VK_COMPONENT_TYPE_MXINT8_EXT = 1000672004,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_FLOAT16_NV = VK_COMPONENT_TYPE_FLOAT16_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_FLOAT32_NV = VK_COMPONENT_TYPE_FLOAT32_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_FLOAT64_NV = VK_COMPONENT_TYPE_FLOAT64_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_SINT8_NV = VK_COMPONENT_TYPE_SINT8_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_SINT16_NV = VK_COMPONENT_TYPE_SINT16_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_SINT32_NV = VK_COMPONENT_TYPE_SINT32_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_SINT64_NV = VK_COMPONENT_TYPE_SINT64_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_UINT8_NV = VK_COMPONENT_TYPE_UINT8_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_UINT16_NV = VK_COMPONENT_TYPE_UINT16_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_UINT32_NV = VK_COMPONENT_TYPE_UINT32_KHR,
  // Provided by VK_NV_cooperative_matrix
    VK_COMPONENT_TYPE_UINT64_NV = VK_COMPONENT_TYPE_UINT64_KHR,
  // Provided by VK_NV_cooperative_vector
    VK_COMPONENT_TYPE_FLOAT_E4M3_NV = VK_COMPONENT_TYPE_FLOAT8_E4M3_EXT,
  // Provided by VK_NV_cooperative_vector
    VK_COMPONENT_TYPE_FLOAT_E5M2_NV = VK_COMPONENT_TYPE_FLOAT8_E5M2_EXT,
} VkComponentTypeKHR;
```

```c
typedef VkComponentTypeKHR VkComponentTypeNV;

```

## Description

  * `VK_COMPONENT_TYPE_FLOAT16_KHR` corresponds to SPIR-V
    `OpTypeFloat` 16.
  * `VK_COMPONENT_TYPE_FLOAT32_KHR` corresponds to SPIR-V
    `OpTypeFloat` 32.
  * `VK_COMPONENT_TYPE_FLOAT64_KHR` corresponds to SPIR-V
    `OpTypeFloat` 64.
  * `VK_COMPONENT_TYPE_SINT8_KHR` corresponds to SPIR-V `OpTypeInt` 8
    0/1.
  * `VK_COMPONENT_TYPE_SINT16_KHR` corresponds to SPIR-V `OpTypeInt`
    16 0/1.
  * `VK_COMPONENT_TYPE_SINT32_KHR` corresponds to SPIR-V `OpTypeInt`
    32 0/1.
  * `VK_COMPONENT_TYPE_SINT64_KHR` corresponds to SPIR-V `OpTypeInt`
    64 0/1.
  * `VK_COMPONENT_TYPE_UINT8_KHR` corresponds to SPIR-V `OpTypeInt` 8
    0/1.
  * `VK_COMPONENT_TYPE_UINT16_KHR` corresponds to SPIR-V `OpTypeInt`
    16 0/1.
  * `VK_COMPONENT_TYPE_UINT32_KHR` corresponds to SPIR-V `OpTypeInt`
    32 0/1.
  * `VK_COMPONENT_TYPE_UINT64_KHR` corresponds to SPIR-V `OpTypeInt`
    64 0/1.
  * `VK_COMPONENT_TYPE_BFLOAT16_KHR` corresponds to SPIR-V
    `OpTypeFloat` 16 BFloat16KHR.
  * `VK_COMPONENT_TYPE_SINT8_PACKED_NV` corresponds to four 8-bit signed
    integers packed in a 32-bit unsigned integer.
  * `VK_COMPONENT_TYPE_UINT8_PACKED_NV` corresponds to four 8-bit
    unsigned integers packed in a 32-bit unsigned integer.
  * `VK_COMPONENT_TYPE_FLOAT_E4M3_NV` corresponds to a floating-point
    type with a sign bit in the most significant bit, followed by four
    exponent bits, followed by three mantissa bits.
  * `VK_COMPONENT_TYPE_FLOAT_E5M2_NV` corresponds to a floating-point
    type with a sign bit in the most significant bit, followed by five
    exponent bits, followed by two mantissa bits.
  * `VK_COMPONENT_TYPE_FLOAT8_E4M3_EXT` corresponds to SPIR-V
    `OpTypeFloat` 8 Float8E4M3EXT.
  * `VK_COMPONENT_TYPE_FLOAT8_E5M2_EXT` corresponds to SPIR-V
    `OpTypeFloat` 8 Float8E5M2EXT.
  * `VK_COMPONENT_TYPE_FLOAT6_E2M3_EXT` corresponds to SPIR-V
    `OpTypeFloat` 6 Float6E2M3EXT.
  * `VK_COMPONENT_TYPE_FLOAT6_E3M2_EXT` corresponds to SPIR-V
    `OpTypeFloat` 6 Float6E3M2EXT.
  * `VK_COMPONENT_TYPE_FLOAT4_E2M1_EXT` corresponds to SPIR-V
    `OpTypeFloat` 4 Float4E2M1EXT.
  * `VK_COMPONENT_TYPE_FLOAT8_UNSIGNED_E8M0_EXT` corresponds to SPIR-V
    `OpTypeFloat` 8 Float8UnsignedE8M0EXT.
  * `VK_COMPONENT_TYPE_MXINT8_EXT` corresponds to SPIR-V
    `OpTypeFloat` 8 MXInt8EXT.

## See Also

reflink:VK_KHR_cooperative_matrix, reflink:VK_NV_cooperative_matrix, reflink:VK_NV_cooperative_vector, [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md), [VkCooperativeMatrixFlexibleDimensionsPropertiesNV](VkCooperativeMatrixFlexibleDimensionsPropertiesNV.md), [VkCooperativeMatrixProperties2EXT](VkCooperativeMatrixProperties2EXT.md), [VkCooperativeMatrixPropertiesKHR](VkCooperativeMatrixPropertiesKHR.md), [VkCooperativeMatrixPropertiesNV](VkCooperativeMatrixPropertiesNV.md), [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkComponentTypeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkConvertCooperativeVectorMatrixInfoNV](VkConvertCooperativeVectorMatrixInfoNV.md), [VkCooperativeMatrixFlexibleDimensionsPropertiesNV](VkCooperativeMatrixFlexibleDimensionsPropertiesNV.md), [VkCooperativeMatrixProperties2EXT](VkCooperativeMatrixProperties2EXT.md), [VkCooperativeMatrixPropertiesKHR](VkCooperativeMatrixPropertiesKHR.md), [VkCooperativeMatrixPropertiesNV](VkCooperativeMatrixPropertiesNV.md), [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md).
