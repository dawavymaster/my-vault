---
title: "VkShaderModuleCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkShaderModuleCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkShaderModuleCreateInfo - Structure specifying parameters of a newly created shader module

## C Specification

The `VkShaderModuleCreateInfo` structure is defined as:

```c
typedef struct VkShaderModuleCreateInfo {
    VkStructureType              sType;
    const void*                  pNext;
    VkShaderModuleCreateFlags    flags;
    size_t                       codeSize;
    const uint32_t*              pCode;
} VkShaderModuleCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `codeSize` is the size, in bytes, of the code pointed to by
    `pCode`.
  * `pCode` is a pointer to code that is used to create the shader
    module.
    The type and format of the code is determined from the content of the
    memory addressed by `pCode`.

## Description

### Valid Usage

  * 
    If pCode is a pointer to SPIR-V code, `codeSize` must be a multiple of 4
  * 
     If pCode is a pointer to SPIR-V code, `pCode` must point to valid SPIR-V code,
     formatted and packed as described by the Khronos SPIR-V      Specification
  * 
     If pCode is a pointer to SPIR-V code, `pCode` must adhere to the validation rules
     described by the Validation Rules within a      Module section of the SPIR-V Environment appendix
  * 
     If pCode is a pointer to SPIR-V code, `pCode` must declare the `Shader` capability
     for SPIR-V code
  * 
     If pCode is a pointer to SPIR-V code, `pCode` must not declare any capability that is
     not supported by the API, as described by the
     Capabilities section of the SPIR-V      Environment appendix
  * 
     If pCode is a pointer to SPIR-V code, and `pCode` declares any of the capabilities
     listed in the SPIR-V Environment
     appendix, one of the corresponding requirements must be satisfied
  * 
     If pCode is a pointer to SPIR-V code, `pCode` must not declare any SPIR-V extension
     that is not supported by the API, as described by the
     Extension section of the SPIR-V      Environment appendix
  * 
     If pCode is a pointer to SPIR-V code, and `pCode` declares any of the SPIR-V extensions
     listed in the SPIR-V Environment
     appendix, one of the corresponding requirements must be satisfied

  * 
    If the `VK_NV_glsl_shader` extension is not enabled, `pCode`
    must be a pointer to SPIR-V code
  * 
    If `pCode` is a pointer to GLSL code, it must be valid GLSL code
    written to the `GL_KHR_vulkan_glsl` GLSL extension specification
  * 
    `codeSize` must be greater than 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SHADER_MODULE_CREATE_INFO`
*  `flags` must be `0`
*  `pCode` must be a valid pointer to an array of $\textrm{codeSize} \over 4$ `uint32_t` values

### Structure Chaining
Extends the structures::
  * [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md)
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)

## See Also

reflink:VK_VERSION_1_0, tlink:VkShaderModuleCreateFlags, [VkStructureType](VkStructureType.md), [vkCreateShaderModule](vkCreateShaderModule.md), [vkGetShaderModuleCreateInfoIdentifierEXT](vkGetShaderModuleCreateInfoIdentifierEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkShaderModuleCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCreateShaderModule](vkCreateShaderModule.md), [vkGetShaderModuleCreateInfoIdentifierEXT](vkGetShaderModuleCreateInfoIdentifierEXT.md).
