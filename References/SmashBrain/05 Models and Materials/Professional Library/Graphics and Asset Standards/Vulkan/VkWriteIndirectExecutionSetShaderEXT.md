---
title: "VkWriteIndirectExecutionSetShaderEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkWriteIndirectExecutionSetShaderEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkWriteIndirectExecutionSetShaderEXT - Struct specifying shader object update information for an indirect execution set

## C Specification

The `VkWriteIndirectExecutionSetShaderEXT` structure is defined as:

```c
typedef struct VkWriteIndirectExecutionSetShaderEXT {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           index;
    VkShaderEXT        shader;
} VkWriteIndirectExecutionSetShaderEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `index` is the element of the set to update.
  * `shader` is the shader to store in the indirect execution set.

## Description

Shaders need not be stored in the Indirect Execution Set according to their
stage.
The only restriction for shader indices within a set is that the value of
the index must be less than the maximum number of shaders in the set.

### Valid Usage
  * 
    `index` must be less than
    [VkIndirectExecutionSetShaderInfoEXT](VkIndirectExecutionSetShaderInfoEXT.md)::`maxShaderCount`
  * 
    `shader` must have been created with
    `VK_SHADER_CREATE_INDIRECT_BINDABLE_BIT_EXT`
  * 
    A shader created with the same [VkShaderStageFlagBits](VkShaderStageFlagBits.md) must have
    been passed in the
    [VkIndirectExecutionSetShaderInfoEXT](VkIndirectExecutionSetShaderInfoEXT.md)::`pInitialShaders` array
  * 
    `index` must not be in use by submitted command buffers

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_WRITE_INDIRECT_EXECUTION_SET_SHADER_EXT`
*  `shader` must be a valid `VkShaderEXT` handle

## See Also

reflink:VK_EXT_device_generated_commands, reflink:VK_EXT_shader_object, `VkShaderEXT`, [VkStructureType](VkStructureType.md), `vkUpdateIndirectExecutionSetShaderEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkWriteIndirectExecutionSetShaderEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectExecutionSetShaderInfoEXT](VkIndirectExecutionSetShaderInfoEXT.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md).
