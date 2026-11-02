---
title: "VkDeviceFaultShaderAbortMessageInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultShaderAbortMessageInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceFaultShaderAbortMessageInfoKHR - Structure specifying message data from `OpAbortKHR`

## C Specification

The `VkDeviceFaultShaderAbortMessageInfoKHR` structure is defined as:

```c
typedef struct VkDeviceFaultShaderAbortMessageInfoKHR {
    VkStructureType    sType;
    void*              pNext;
    uint64_t           messageDataSize;
    void*              pMessageData;
} VkDeviceFaultShaderAbortMessageInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `messageDataSize` is the size of `pMessageData` in bytes.
    If `pMessageData` is `NULL`, this value is populated by the
    implementation.
  * `pMessageData` is `NULL` or a pointer to `messageDataSize` bytes
    of data, which will be populated with data for messages reported via
    `OpAbortKHR`.
    If `pMessageData` is `NULL` then `messageDataSize` will be populated
    with the required size.

## Description

This structure can be included in the `pNext` chain of
[VkDeviceFaultDebugInfoKHR](VkDeviceFaultDebugInfoKHR.md) to retrieve messages returned by
`OpAbortKHR` instructions.

`pMessageData` is populated with a series of $(size,payload)$ pairs,
each aligned to 8-byte boundaries.
The $size$ in each pair is a 64-bit integer indicating the number of
bytes in the subsequent $payload$.
The data in $payload$ is laid out in the exact manner specified in the
`OpAbortKHR` instruction by the message type, with no modifications.
If multiple messages are present, the next message size will always be at
the following 8-byte aligned offset after the payload ends.

Implementations must report the message reported by the first
`OpAbortKHR` instruction executed in an invocation for this device.
They may report additional messages if other invocations continued to
execute after the abort instruction was executed.

**NOTE**
Even though shading languages may provide definitions for printf-style abort
commands, no formatting is performed by the Vulkan implementation.
Applications should consult documentation for the shader language they are
using on how abort messages are packed, so that they can unpack them after
they are queried.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_FAULT_SHADER_ABORT_MESSAGE_INFO_KHR`

### Structure Chaining
Extends the structure::
  * [VkDeviceFaultDebugInfoKHR](VkDeviceFaultDebugInfoKHR.md)

## See Also

reflink:VK_KHR_shader_abort, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultShaderAbortMessageInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceFaultDebugInfoKHR](VkDeviceFaultDebugInfoKHR.md), [VkStructureType](VkStructureType.md).
