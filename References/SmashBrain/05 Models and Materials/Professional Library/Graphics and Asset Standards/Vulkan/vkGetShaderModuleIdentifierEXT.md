---
title: "vkGetShaderModuleIdentifierEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkGetShaderModuleIdentifierEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetShaderModuleIdentifierEXT - Query a unique identifier for a shader module

## C Specification

Shader modules have unique identifiers associated with them.
To query an implementation provided identifier, call:

```c
void vkGetShaderModuleIdentifierEXT(
    VkDevice                                    device,
    VkShaderModule                              shaderModule,
    VkShaderModuleIdentifierEXT*                pIdentifier);
```

## Parameters

  * `device` is the logical device that created the shader module.
  * `shaderModule` is the handle of the shader module.
  * `pIdentifier` is a pointer to the returned
    [VkShaderModuleIdentifierEXT](VkShaderModuleIdentifierEXT.md).

## Description

The identifier returned by the implementation must only depend on
`shaderModuleIdentifierAlgorithmUUID` and information provided in the
[VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) which created `shaderModule`.
The implementation may return equal identifiers for two different
[VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structures if the difference does not affect
pipeline compilation.
Identifiers are only meaningful on different `VkDevice` objects if the
device the identifier was queried from had the same
[`shaderModuleIdentifierAlgorithmUUID`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-shaderModuleIdentifierAlgorithmUUID) as the device consuming the
identifier.

### Valid Usage
  * 
    The [`shaderModuleIdentifier`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderModuleIdentifier)
    feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `shaderModule` must be a valid `VkShaderModule` handle
*  `pIdentifier` must be a valid pointer to a [VkShaderModuleIdentifierEXT](VkShaderModuleIdentifierEXT.md) structure
*  `shaderModule` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_EXT_shader_module_identifier, `VkDevice`, `VkShaderModule`, [VkShaderModuleIdentifierEXT](VkShaderModuleIdentifierEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetShaderModuleIdentifierEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkShaderModuleIdentifierEXT](VkShaderModuleIdentifierEXT.md).
