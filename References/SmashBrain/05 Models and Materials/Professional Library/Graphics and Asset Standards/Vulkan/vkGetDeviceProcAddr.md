---
title: "vkGetDeviceProcAddr"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# vkGetDeviceProcAddr

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDeviceProcAddr - Return a function pointer for a command

## C Specification

In order to support systems with multiple Vulkan implementations, the
function pointers returned by [vkGetInstanceProcAddr](vkGetInstanceProcAddr.md) may point to
dispatch code that calls a different real implementation for different
`VkDevice` objects or their child objects.
The overhead of the internal dispatch for `VkDevice` objects can be
avoided by obtaining device-specific function pointers for any commands that
use a device or device-child object as their dispatchable object.
Such function pointers can be obtained by calling:

```c
PFN_vkVoidFunction vkGetDeviceProcAddr(
    VkDevice                                    device,
    const char*                                 pName);
```

## Description

The table below defines the various use cases for `vkGetDeviceProcAddr`
and expected return value ("`fp`" is "`function pointer`") for each case.
A valid returned function pointer ("`fp`") must not be `NULL`.

The returned function pointer is of type tlink:PFN_vkVoidFunction, and must
be cast to the type of the command being queried before use.
The function pointer must only be called with a dispatchable object (the
first parameter) that is `device` or a child of `device`.

### `vkGetDeviceProcAddr` behavior
```text
| `device`   | `pName`                      | return value
| `NULL`         | *^1^                             | undefined:
| invalid device | *^1^                             | undefined:
| device         | `NULL`                           | undefined:
| device         | requested core version^2^ device-level dispatchable command^3^ | fp^4^
| device         | enabled extension device-level dispatchable command^3^ | fp^4^
2+| any other case, not covered above               | `NULL`
```

1::
    "*" means any representable value for the parameter (including valid
    values, invalid values, and `NULL`).

2::
    Device-level commands which are part of the core version specified by
    [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` when creating the instance
    will always return a valid function pointer.
    If the [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5) feature is enabled,
    core commands beyond that version which are supported by the
    implementation will return `NULL`, otherwise the implementation may
    either return `NULL` or a function pointer.
    If a function pointer is returned, it must not be called.

3::
    In this function, device-level excludes all physical-device-level
    commands.

4::
    The returned function pointer must only be called with a dispatchable
    object (the first parameter) that is `device` or a child of
    `device` e.g. `VkDevice`, `VkQueue`, or
    [VkCommandBuffer](VkCommandBuffer.md).

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pName` must be a null-terminated UTF-8 string

## See Also

tlink:PFN_vkVoidFunction, reflink:VK_VERSION_1_0, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeviceProcAddr).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkCommandBuffer](VkCommandBuffer.md), [vkGetInstanceProcAddr](vkGetInstanceProcAddr.md).
