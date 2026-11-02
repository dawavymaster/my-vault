---
title: "VkDeviceAddressBindingCallbackDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceAddressBindingCallbackDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceAddressBindingCallbackDataEXT - Structure specifying parameters returned to the callback

## C Specification

The definition of `VkDeviceAddressBindingCallbackDataEXT` is:

```c
typedef struct VkDeviceAddressBindingCallbackDataEXT {
    VkStructureType                   sType;
    void*                             pNext;
    VkDeviceAddressBindingFlagsEXT    flags;
    VkDeviceAddress                   baseAddress;
    VkDeviceSize                      size;
    VkDeviceAddressBindingTypeEXT     bindingType;
} VkDeviceAddressBindingCallbackDataEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkDeviceAddressBindingFlagBitsEXT`
    specifying additional information about the binding event that caused
    the callback to be called.
  * `baseAddress` is a GPU-accessible virtual address identifying the
    start of a region of the virtual address space associated with a Vulkan
    object, as identified by the `pObjects` member of
    [VkDebugUtilsMessengerCallbackDataEXT](VkDebugUtilsMessengerCallbackDataEXT.md).
  * `size` is the size in bytes of a region of GPU-accessible virtual
    address space.
  * `bindingType` is a `VkDeviceAddressBindingTypeEXT` specifying
    the type of binding event that caused the callback to be called.

## Description

If the [`reportAddressBinding`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-reportAddressBinding) feature
is enabled and the implementation binds or unbinds a region of virtual
address space associated with a Vulkan object, the implementation must
submit a debug message with the following properties:

  * `messageSeverity` equal to
    `VK_DEBUG_UTILS_MESSAGE_SEVERITY_INFO_BIT_EXT`
  * `messageTypes` equal to
    `VK_DEBUG_UTILS_MESSAGE_TYPE_DEVICE_ADDRESS_BINDING_BIT_EXT`
  * [VkDebugUtilsMessengerCallbackDataEXT](VkDebugUtilsMessengerCallbackDataEXT.md)::`pObjects` must
    identify the associated Vulkan object
  * `VkDeviceAddressBindingCallbackDataEXT` must be included in the
    `pNext` chain of [VkDebugUtilsMessengerCallbackDataEXT](VkDebugUtilsMessengerCallbackDataEXT.md)

These debug messages must be emitted both for GPU virtual address space
regions that are explicitly bound to a Vulkan object via the
`vkBind`*Memory/`vkBind`*Memory2 functions, and for those that are
implicitly generated via memory allocation or importing external memory.

An implementation may report binding events associated with a Vulkan object
via `VkDebugUtilsMessengerEXT` prior to the object becoming visible to
an application via other Vulkan commands.
For example, object creation functions may report binding events that occur
during an object's creation.
In such cases, `VkDeviceAddressBindingCallbackDataEXT`::`flags`
must include `VK_DEVICE_ADDRESS_BINDING_INTERNAL_OBJECT_BIT_EXT`.

Object handles reported in this manner are not
[valid object handles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-validusage-handles), and must not be
used as an input parameter to any Vulkan command.

Any valid object handle returned by an object creation function must match
the handle specified via any previously reported binding events associated
with the object's creation.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_ADDRESS_BINDING_CALLBACK_DATA_EXT`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkDeviceAddressBindingFlagBitsEXT` values
*  `baseAddress` must be a valid `VkDeviceAddress` value
*  `bindingType` must be a valid `VkDeviceAddressBindingTypeEXT` value

### Structure Chaining
Extends the structure::
  * [VkDebugUtilsMessengerCallbackDataEXT](VkDebugUtilsMessengerCallbackDataEXT.md)

## See Also

reflink:VK_EXT_device_address_binding_report, `VkDeviceAddress`, tlink:VkDeviceAddressBindingFlagsEXT, `VkDeviceAddressBindingTypeEXT`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceAddressBindingCallbackDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDebugUtilsMessengerCallbackDataEXT](VkDebugUtilsMessengerCallbackDataEXT.md), [VkStructureType](VkStructureType.md).
