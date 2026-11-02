---
title: "VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV - Structure describing device-generated commands properties that can be supported by an implementation

## C Specification

The `VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV` structure is
defined as:

```c
typedef struct VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           maxGraphicsShaderGroupCount;
    uint32_t           maxIndirectSequenceCount;
    uint32_t           maxIndirectCommandsTokenCount;
    uint32_t           maxIndirectCommandsStreamCount;
    uint32_t           maxIndirectCommandsTokenOffset;
    uint32_t           maxIndirectCommandsStreamStride;
    uint32_t           minSequencesCountBufferOffsetAlignment;
    uint32_t           minSequencesIndexBufferOffsetAlignment;
    uint32_t           minIndirectCommandsBufferOffsetAlignment;
} VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `maxGraphicsShaderGroupCount` is the maximum number of shader groups
    in [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md).
  * `maxIndirectSequenceCount` is the maximum number of sequences in
    [VkGeneratedCommandsInfoNV](VkGeneratedCommandsInfoNV.md) and in
    [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md).
  * `maxIndirectCommandsTokenCount` is the maximum number of tokens in
    [VkIndirectCommandsLayoutCreateInfoNV](VkIndirectCommandsLayoutCreateInfoNV.md).
  * `maxIndirectCommandsStreamCount` is the maximum number of streams in
    [VkIndirectCommandsLayoutCreateInfoNV](VkIndirectCommandsLayoutCreateInfoNV.md).
  * `maxIndirectCommandsTokenOffset` is the maximum offset in
    [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md).
  * `maxIndirectCommandsStreamStride` is the maximum stream stride in
    [VkIndirectCommandsLayoutCreateInfoNV](VkIndirectCommandsLayoutCreateInfoNV.md).
  * `minSequencesCountBufferOffsetAlignment` is the minimum alignment
    for memory addresses which can be used in
    [VkGeneratedCommandsInfoNV](VkGeneratedCommandsInfoNV.md).
  * `minSequencesIndexBufferOffsetAlignment` is the minimum alignment
    for memory addresses which can be used in
    [VkGeneratedCommandsInfoNV](VkGeneratedCommandsInfoNV.md).
  * `minIndirectCommandsBufferOffsetAlignment` is the minimum alignment
    for memory addresses used in `VkIndirectCommandsStreamNV`, and as
    preprocess buffer in [VkGeneratedCommandsInfoNV](VkGeneratedCommandsInfoNV.md).

## Description

If the `VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_DEVICE_GENERATED_COMMANDS_PROPERTIES_NV`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_NV_device_generated_commands, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGeneratedCommandsInfoNV](VkGeneratedCommandsInfoNV.md), [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md), [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md), [VkIndirectCommandsLayoutCreateInfoNV](VkIndirectCommandsLayoutCreateInfoNV.md), [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md).
