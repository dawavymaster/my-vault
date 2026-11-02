---
title: "VkAddressCommandFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fundamentals.adoc"
license: "CC-BY-4.0"
---

# VkAddressCommandFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fundamentals.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAddressCommandFlagBitsKHR - Bitmask specifying address copy parameters

## C Specification

Bits which can be set in a tlink:VkAddressCommandFlagsKHR mask are:

```c
typedef enum VkAddressCommandFlagBitsKHR {
    VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR = 0x00000001,
    VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR = 0x00000002,
    VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR = 0x00000004,
    VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR = 0x00000008,
  // Provided by VK_KHR_device_address_commands with VK_EXT_transform_feedback
    VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR = 0x00000010,
  // Provided by VK_KHR_device_address_commands with VK_EXT_transform_feedback
    VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR = 0x00000020,
} VkAddressCommandFlagBitsKHR;
```

## Description

  * `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR` specifies that an address
    range is allocated from protected memory.
  * `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR` specifies that an address
    range will be fully bound to physical memory when accessed.
  * `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` specifies that all
    buffers containing any part of an address range were created with the
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage.
  * `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR` specifies
    that whether buffers containing any part of an address range were
    created with `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage or not is
    unknown.
  * `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
    specifies that all buffers containing any part of an address range are
    allocated with the
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT` usage.
  * `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
    specifies that whether buffers containing any part of an address range
    were created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT` usage or not is
    unknown.

If neither `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` nor
`VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR` are specified,
the address range must not be aliased with any buffer allocated with the
`VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`.
If neither `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
nor `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
are specified, the address range must not be aliased with any buffer
allocated with the `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`.

**NOTE**
Buffers can return overlapping address ranges if they are bound to
overlapping ranges of a `VkDeviceMemory` object.
Applications should ensure that if they do this kind of aliasing, that they
consistently either include or do not include
`VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`
and `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`
on aliased buffers when considering these flags.

## See Also

reflink:VK_KHR_device_address_commands, tlink:VkAddressCommandFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAddressCommandFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
