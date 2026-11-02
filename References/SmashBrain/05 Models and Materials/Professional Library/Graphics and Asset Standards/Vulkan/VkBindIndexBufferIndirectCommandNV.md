---
title: "VkBindIndexBufferIndirectCommandNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkBindIndexBufferIndirectCommandNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBindIndexBufferIndirectCommandNV - Structure specifying input data for a single index buffer command token

## C Specification

The `VkBindIndexBufferIndirectCommandNV` structure specifies the input
data for the `VK_INDIRECT_COMMANDS_TOKEN_TYPE_INDEX_BUFFER_NV` token.

```c
typedef struct VkBindIndexBufferIndirectCommandNV {
    VkDeviceAddress    bufferAddress;
    uint32_t           size;
    VkIndexType        indexType;
} VkBindIndexBufferIndirectCommandNV;
```

## Members

  * `bufferAddress` specifies a physical address of the `VkBuffer`
    used as index buffer.
  * `size` is the byte size range which is available for this operation
    from the provided address.
  * `indexType` is a `VkIndexType` value specifying how indices are
    treated.
    Instead of the Vulkan enum values, a custom `uint32_t` value can be
    mapped to `VkIndexType` by specifying the
    [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md)::`pIndexTypes` and
    [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md)::`pIndexTypeValues` arrays.

## Description

### Valid Usage
  * 
    The buffer's usage flag from which the address was acquired must have
    the `VK_BUFFER_USAGE_INDEX_BUFFER_BIT` bit set
  * 
    The `bufferAddress` must be aligned to the `indexType` used

### Valid Usage (Implicit)
*  `bufferAddress` must be a valid `VkDeviceAddress` value
*  `indexType` must be a valid `VkIndexType` value

## See Also

reflink:VK_NV_device_generated_commands, `VkDeviceAddress`, `VkIndexType`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindIndexBufferIndirectCommandNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md).
