---
title: "vkGetInstanceProcAddr"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# vkGetInstanceProcAddr

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetInstanceProcAddr - Return a function pointer for a command

## C Specification

Function pointers for all Vulkan commands can be obtained by calling:

```c
PFN_vkVoidFunction vkGetInstanceProcAddr(
    VkInstance                                  instance,
    const char*                                 pName);
```

## Parameters

  * `instance` is the instance that the function pointer will be
    compatible with, or `NULL` for commands not dependent on any instance.
  * `pName` is the name of the command to obtain.

## Description

`vkGetInstanceProcAddr` itself is obtained in a platform- and loader-
specific manner.
Typically, the loader library will export this command as a function symbol,
so applications can link against the loader library, or load it dynamically
and look up the symbol using platform-specific APIs.

The table below defines the various use cases for
`vkGetInstanceProcAddr` and expected return value ("`fp`" is "`function
pointer`") for each case.
A valid returned function pointer ("`fp`") must not be `NULL`.

The returned function pointer is of type tlink:PFN_vkVoidFunction, and must
be cast to the type of the command being queried before use.

### `vkGetInstanceProcAddr` behavior
```text
| `instance`   | `pName`                                  | return value
| *^1^             | `NULL`                                       | undefined:
| invalid non-`NULL` instance | *^1^                              | undefined:
| `NULL`           | _global command_^2^                          | fp
| `NULL`           | `vkGetInstanceProcAddr`                  | fp^5^
| instance         | `vkGetInstanceProcAddr`                  | fp
| instance         | core _dispatchable command_                  | fp^3^
| instance         | enabled instance extension dispatchable command for `instance`    | fp^3^
| instance         | available device extension^4^ dispatchable command for `instance` | fp^3^
2+|  any other case, not covered above                            | `NULL`
```

1::
    "*" means any representable value for the parameter (including valid
    values, invalid values, and `NULL`).

2::
    The global commands are:
`vkEnumerateInstanceVersion`,
    [vkEnumerateInstanceExtensionProperties](vkEnumerateInstanceExtensionProperties.md),
    [vkEnumerateInstanceLayerProperties](vkEnumerateInstanceLayerProperties.md), and [vkCreateInstance](vkCreateInstance.md).
    Dispatchable commands are all other commands which are not global.

3::
    The returned function pointer must only be called with a dispatchable
    object (the first parameter) that is `instance` or a child of
    `instance`, e.g. `VkInstance`, [VkPhysicalDevice](VkPhysicalDevice.md),
    `VkDevice`, `VkQueue`, or [VkCommandBuffer](VkCommandBuffer.md).

4::
    An "`available device extension`" is a device extension supported by any
    physical device enumerated by `instance`.

5::
Starting with Vulkan 1.2, 
    `vkGetInstanceProcAddr` can resolve itself with a `NULL` instance
    pointer.

### Valid Usage (Implicit)
*  If `instance` is not `NULL`, `instance` must be a valid `VkInstance` handle
*  `pName` must be a null-terminated UTF-8 string

## See Also

tlink:PFN_vkVoidFunction, reflink:VK_VERSION_1_0, `VkInstance`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetInstanceProcAddr).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDevice](VkPhysicalDevice.md), [vkCreateInstance](vkCreateInstance.md), [vkEnumerateInstanceExtensionProperties](vkEnumerateInstanceExtensionProperties.md), [vkEnumerateInstanceLayerProperties](vkEnumerateInstanceLayerProperties.md).
