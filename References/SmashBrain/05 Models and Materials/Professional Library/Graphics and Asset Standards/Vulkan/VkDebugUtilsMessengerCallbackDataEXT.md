---
title: "VkDebugUtilsMessengerCallbackDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDebugUtilsMessengerCallbackDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDebugUtilsMessengerCallbackDataEXT - Structure specifying parameters returned to the callback

## C Specification

The definition of `VkDebugUtilsMessengerCallbackDataEXT` is:

```c
typedef struct VkDebugUtilsMessengerCallbackDataEXT {
    VkStructureType                              sType;
    const void*                                  pNext;
    VkDebugUtilsMessengerCallbackDataFlagsEXT    flags;
    const char*                                  pMessageIdName;
    int32_t                                      messageIdNumber;
    const char*                                  pMessage;
    uint32_t                                     queueLabelCount;
    const VkDebugUtilsLabelEXT*                  pQueueLabels;
    uint32_t                                     cmdBufLabelCount;
    const VkDebugUtilsLabelEXT*                  pCmdBufLabels;
    uint32_t                                     objectCount;
    const VkDebugUtilsObjectNameInfoEXT*         pObjects;
} VkDebugUtilsMessengerCallbackDataEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is `0` and is reserved for future use.
  * `pMessageIdName` is `NULL` or a null-terminated UTF-8 string that
    identifies the particular message ID that is associated with the
    provided message.
    If the message corresponds to a validation layer message, then this
    string will be the VUID.
  * `messageIdNumber` is the ID number of the triggering message.
    If the message corresponds to a validation layer message, then this
    number is an internal hash of the VUID.
  * `pMessage` is
    `NULL` if `messageTypes` is equal to
    `VK_DEBUG_UTILS_MESSAGE_TYPE_DEVICE_ADDRESS_BINDING_BIT_EXT`, or
    a null-terminated UTF-8 string detailing the trigger conditions.
    If the message corresponds to a validation layer message, then this will
    contain the main message with the specification text and link.
  * `queueLabelCount` is a count of items contained in the
    `pQueueLabels` array.
  * `pQueueLabels` is `NULL` or a pointer to an array of
    [VkDebugUtilsLabelEXT](VkDebugUtilsLabelEXT.md) active in the current `VkQueue` at the
    time the callback was triggered.
    Refer to [Queue Labels](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-queue-labels) for more information.
  * `cmdBufLabelCount` is a count of items contained in the
    `pCmdBufLabels` array.
  * `pCmdBufLabels` is `NULL` or a pointer to an array of
    [VkDebugUtilsLabelEXT](VkDebugUtilsLabelEXT.md) active in the current [VkCommandBuffer](VkCommandBuffer.md)
    at the time the callback was triggered.
    Refer to [Command Buffer Labels](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#debugging-command-buffer-labels) for
    more information.
  * `objectCount` is a count of items contained in the `pObjects`
    array.
  * `pObjects` is a pointer to an array of
    [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md) objects related to the detected
    issue.
    The array is roughly in order of importance, but the 0th element is
    always guaranteed to be the most important object for this message.

## Description

**NOTE**
This structure should only be considered valid during the lifetime of the
triggered callback.

Since adding queue and command buffer labels behaves like pushing and
popping onto a stack, the order of both `pQueueLabels` and
`pCmdBufLabels` is based on the order the labels were defined.
The result is that the first label in either `pQueueLabels` or
`pCmdBufLabels` will be the first defined (and therefore the oldest)
while the last label in each list will be the most recent.

**NOTE**
`pQueueLabels` will only be non-`NULL` if one of the objects in
`pObjects` can be related directly to a defined `VkQueue` which has
had one or more labels associated with it.

Likewise, `pCmdBufLabels` will only be non-`NULL` if one of the objects
in `pObjects` can be related directly to a defined [VkCommandBuffer](VkCommandBuffer.md)
which has had one or more labels associated with it.
Additionally, while command buffer labels allow for beginning and ending
across different command buffers, the debug messaging framework cannot
guarantee that labels in `pCmdBufLabels` will contain those defined
outside of the associated command buffer.
This is partially due to the fact that the association of one command buffer
with another may not have been defined at the time the debug message is
triggered.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEBUG_UTILS_MESSENGER_CALLBACK_DATA_EXT`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkDeviceAddressBindingCallbackDataEXT](VkDeviceAddressBindingCallbackDataEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`
*  If `pMessageIdName` is not `NULL`, `pMessageIdName` must be a null-terminated UTF-8 string
*  If `pMessage` is not `NULL`, `pMessage` must be a null-terminated UTF-8 string
*  If `queueLabelCount` is not `0`, `pQueueLabels` must be a valid pointer to an array of `queueLabelCount` valid [VkDebugUtilsLabelEXT](VkDebugUtilsLabelEXT.md) structures
*  If `cmdBufLabelCount` is not `0`, `pCmdBufLabels` must be a valid pointer to an array of `cmdBufLabelCount` valid [VkDebugUtilsLabelEXT](VkDebugUtilsLabelEXT.md) structures
*  If `objectCount` is not `0`, `pObjects` must be a valid pointer to an array of `objectCount` valid [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md) structures

## See Also

tlink:PFN_vkDebugUtilsMessengerCallbackEXT, reflink:VK_EXT_debug_utils, [VkDebugUtilsLabelEXT](VkDebugUtilsLabelEXT.md), tlink:VkDebugUtilsMessengerCallbackDataFlagsEXT, [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkStructureType](VkStructureType.md), [vkSubmitDebugUtilsMessageEXT](vkSubmitDebugUtilsMessageEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDebugUtilsMessengerCallbackDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDebugUtilsLabelEXT](VkDebugUtilsLabelEXT.md), [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkDeviceAddressBindingCallbackDataEXT](VkDeviceAddressBindingCallbackDataEXT.md), [VkStructureType](VkStructureType.md), [vkSubmitDebugUtilsMessageEXT](vkSubmitDebugUtilsMessageEXT.md).
