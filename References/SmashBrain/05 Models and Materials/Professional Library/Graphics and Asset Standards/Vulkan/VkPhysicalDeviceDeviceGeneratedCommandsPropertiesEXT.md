---
title: "VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT - Structure describing device-generated commands properties that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT` structure is
defined as:

```c
typedef struct VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT {
    VkStructureType                        sType;
    void*                                  pNext;
    uint32_t                               maxIndirectPipelineCount;
    uint32_t                               maxIndirectShaderObjectCount;
    uint32_t                               maxIndirectSequenceCount;
    uint32_t                               maxIndirectCommandsTokenCount;
    uint32_t                               maxIndirectCommandsTokenOffset;
    uint32_t                               maxIndirectCommandsIndirectStride;
    VkIndirectCommandsInputModeFlagsEXT    supportedIndirectCommandsInputModes;
    VkShaderStageFlags                     supportedIndirectCommandsShaderStages;
    VkShaderStageFlags                     supportedIndirectCommandsShaderStagesPipelineBinding;
    VkShaderStageFlags                     supportedIndirectCommandsShaderStagesShaderBinding;
    VkBool32                               deviceGeneratedCommandsTransformFeedback;
    VkBool32                               deviceGeneratedCommandsMultiDrawIndirectCount;
} VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `maxIndirectPipelineCount` is
    the maximum number of pipelines passed to
    [vkCreateIndirectExecutionSetEXT](vkCreateIndirectExecutionSetEXT.md).
  * 
    `maxIndirectShaderObjectCount` is the maximum number of shader
    objects passed to [vkCreateIndirectExecutionSetEXT](vkCreateIndirectExecutionSetEXT.md).
    If this value is zero, binding shader objects indirectly is not
    supported.
  *  `maxIndirectSequenceCount` is
    the maximum number of sequences in [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md) and
    in [VkGeneratedCommandsMemoryRequirementsInfoEXT](VkGeneratedCommandsMemoryRequirementsInfoEXT.md).
  * 
    `maxIndirectCommandsTokenCount` is the maximum number of tokens in
    [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md).
  * 
    `maxIndirectCommandsTokenOffset` is the maximum offset in
    [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md).
  * 
    `maxIndirectCommandsIndirectStride` is the maximum stream stride in
    [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md).
  * 
    `supportedIndirectCommandsInputModes` indicates the supported input
    modes.
  * 
    `supportedIndirectCommandsShaderStages` indicates the stages which
    can be used to generate indirect commands.
    Implementations are required to support, at minimum:
    `VK_SHADER_STAGE_VERTEX_BIT`, `VK_SHADER_STAGE_FRAGMENT_BIT`,
    `VK_SHADER_STAGE_COMPUTE_BIT`.
  * 
    `supportedIndirectCommandsShaderStagesPipelineBinding` indicates the
    stages which can be used within indirect execution sets for indirectly
    binding shader stages using pipelines.
  * 
    `supportedIndirectCommandsShaderStagesShaderBinding` indicates the
    stages which can be used within indirect execution sets for indirectly
    binding shader stages using shader objects.
  * 
    `deviceGeneratedCommandsTransformFeedback` indicates whether the
    implementation supports interactions with
    ``VK_EXT_transform_feedback`` for pipelines not created with
    `VK_PIPELINE_CREATE_2_INDIRECT_BINDABLE_BIT_EXT`.
  * 
    `deviceGeneratedCommandsMultiDrawIndirectCount` indicates whether
    the implementation supports COUNT variants of multi-draw indirect
    tokens.

## Description

If the `VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEVICE_GENERATED_COMMANDS_PROPERTIES_EXT`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_device_generated_commands, `VkBool32`, tlink:VkIndirectCommandsInputModeFlagsEXT, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGeneratedCommandsInfoEXT](VkGeneratedCommandsInfoEXT.md), [VkGeneratedCommandsMemoryRequirementsInfoEXT](VkGeneratedCommandsMemoryRequirementsInfoEXT.md), [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md), [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md), [vkCreateIndirectExecutionSetEXT](vkCreateIndirectExecutionSetEXT.md).
