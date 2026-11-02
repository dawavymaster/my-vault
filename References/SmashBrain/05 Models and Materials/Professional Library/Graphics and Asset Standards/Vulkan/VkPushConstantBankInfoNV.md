---
title: "VkPushConstantBankInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkPushConstantBankInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPushConstantBankInfoNV - Structure specifying push constant bank information

## C Specification

The `VkPushConstantBankInfoNV` structure is defined as:

```c
typedef struct VkPushConstantBankInfoNV {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           bank;
} VkPushConstantBankInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `bank` is the index of the hardware bank into which the data is
    pushed.

## Description

This structure can be chained to `VkPushDataInfoEXT`,
[VkPushConstantsInfo](VkPushConstantsInfo.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), and
[VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md) via the `pNext` chain to specify
push constant bank placement:

  * When chained to `VkPushDataInfoEXT`, it specifies the hardware bank
    into which [vkCmdPushDataEXT](vkCmdPushDataEXT.md) pushes the data.
  * When chained to [VkPushConstantsInfo](VkPushConstantsInfo.md), it specifies the hardware
    bank into which `vkCmdPushConstants2` pushes the constants.
  * When chained to [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), it specifies
    the hardware push data bank from which the push data is read.
  * When chained to [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md) with
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT`, it specifies the
    hardware bank into which indirect push data is placed.

This allows for more flexible push constant management in descriptor heap
scenarios where shaders access different root descriptors with specific bank
requirements.

### Valid Usage
  * 
    When chained to `VkPushDataInfoEXT`, if the command buffer is
    executing graphics operations, `bank` must be less than
    [VkPhysicalDevicePushConstantBankPropertiesNV](VkPhysicalDevicePushConstantBankPropertiesNV.md)::`maxGraphicsPushDataBanks`
  * 
    When chained to `VkPushDataInfoEXT`, if the command buffer is
    executing compute operations, `bank` must be less than
    [VkPhysicalDevicePushConstantBankPropertiesNV](VkPhysicalDevicePushConstantBankPropertiesNV.md)::`maxComputePushDataBanks`
  * 
    When chained to [VkPushConstantsInfo](VkPushConstantsInfo.md), if
    VkPushConstantsInfo::stageFlags includes a graphics stage then
    `bank` must be less than
    [VkPhysicalDevicePushConstantBankPropertiesNV](VkPhysicalDevicePushConstantBankPropertiesNV.md)::`maxGraphicsPushConstantBanks`
  * 
    When chained to [VkPushConstantsInfo](VkPushConstantsInfo.md), if
    VkPushConstantsInfo::stageFlags includes a compute stage then `bank`
    must be less than
    [VkPhysicalDevicePushConstantBankPropertiesNV](VkPhysicalDevicePushConstantBankPropertiesNV.md)::`maxComputePushConstantBanks`
  * 
    When chained to [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md) for a graphics
    shader stage, `bank` must be less than
    [VkPhysicalDevicePushConstantBankPropertiesNV](VkPhysicalDevicePushConstantBankPropertiesNV.md)::`maxGraphicsPushDataBanks`
  * 
    When chained to [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md) for a compute
    shader stage, `bank` must be less than
    [VkPhysicalDevicePushConstantBankPropertiesNV](VkPhysicalDevicePushConstantBankPropertiesNV.md)::`maxComputePushDataBanks`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PUSH_CONSTANT_BANK_INFO_NV`

### Structure Chaining
Extends the structures::
  * [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md)
  * [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md)
  * [VkPushConstantsInfo](VkPushConstantsInfo.md)
  * `VkPushDataInfoEXT`

## See Also

reflink:VK_NV_push_constant_bank, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPushConstantBankInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md), [VkPhysicalDevicePushConstantBankPropertiesNV](VkPhysicalDevicePushConstantBankPropertiesNV.md), [VkPushConstantsInfo](VkPushConstantsInfo.md), [VkStructureType](VkStructureType.md), [vkCmdPushDataEXT](vkCmdPushDataEXT.md).
