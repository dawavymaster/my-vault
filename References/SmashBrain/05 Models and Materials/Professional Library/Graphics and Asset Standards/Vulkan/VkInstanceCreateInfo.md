---
title: "VkInstanceCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc"
license: "CC-BY-4.0"
---

# VkInstanceCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/initialization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkInstanceCreateInfo - Structure specifying parameters of a newly created instance

## C Specification

The `VkInstanceCreateInfo` structure is defined as:

```c
typedef struct VkInstanceCreateInfo {
    VkStructureType             sType;
    const void*                 pNext;
    VkInstanceCreateFlags       flags;
    const VkApplicationInfo*    pApplicationInfo;
    uint32_t                    enabledLayerCount;
    const char* const*          ppEnabledLayerNames;
    uint32_t                    enabledExtensionCount;
    const char* const*          ppEnabledExtensionNames;
} VkInstanceCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkInstanceCreateFlagBits` indicating
    the behavior of the instance.
  * `pApplicationInfo` is `NULL` or a pointer to a
    [VkApplicationInfo](VkApplicationInfo.md) structure.
    If not `NULL`, this information helps implementations recognize behavior
    inherent to classes of applications.
    [VkApplicationInfo](VkApplicationInfo.md) is defined in detail below.
  * `enabledLayerCount` is the number of global layers to enable.
  * `ppEnabledLayerNames` is a pointer to an array of
    `enabledLayerCount` null-terminated UTF-8 strings containing the
    names of layers to enable for the created instance.
    The layers are loaded in the order they are listed in this array, with
    the first array element being the closest to the application, and the
    last array element being the closest to the driver.
    See the [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-layers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-layers) section for further details.
  * `enabledExtensionCount` is the number of global extensions to
    enable.
  * `ppEnabledExtensionNames` is a pointer to an array of
    `enabledExtensionCount` null-terminated UTF-8 strings containing the
    names of extensions to enable.

## Description

To capture events that occur while creating or destroying an instance, an
application can link a
[VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md) structure
or a
[VkDebugUtilsMessengerCreateInfoEXT](VkDebugUtilsMessengerCreateInfoEXT.md) structure
to the `pNext` chain of the `VkInstanceCreateInfo` structure passed
to [vkCreateInstance](vkCreateInstance.md).
This callback is only valid for the duration of the [vkCreateInstance](vkCreateInstance.md)
and the [vkDestroyInstance](vkDestroyInstance.md) call.
Use
[vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md)
or
[vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md)
to create persistent callback objects.

An application can add additional drivers by including the
[VkDirectDriverLoadingListLUNARG](VkDirectDriverLoadingListLUNARG.md) structure in the `pNext` chain of
the `VkInstanceCreateInfo` structure passed to [vkCreateInstance](vkCreateInstance.md).

**NOTE**
[VkDirectDriverLoadingListLUNARG](VkDirectDriverLoadingListLUNARG.md) allows applications to ship drivers
with themselves.
Only drivers that are designed to work with it should be used, such as
drivers that implement Vulkan in software or that implement Vulkan by
translating it to a different API.
Any driver that requires installation should not be used, such as hardware
drivers.

### Valid Usage
  * 
    If the `pNext` chain of `VkInstanceCreateInfo` includes a
    [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md) structure, the list of enabled
    extensions in `ppEnabledExtensionNames` must contain
    ``VK_EXT_debug_report``
  * 
    If the `pNext` chain of `VkInstanceCreateInfo` includes a
    [VkDebugUtilsMessengerCreateInfoEXT](VkDebugUtilsMessengerCreateInfoEXT.md) structure, the list of enabled
    extensions in `ppEnabledExtensionNames` must contain
    ``VK_EXT_debug_utils``
  * 
    If the `pNext` chain includes a
    [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md) structure, its
    `exportObjectType` member must be either
    `VK_EXPORT_METAL_OBJECT_TYPE_METAL_DEVICE_BIT_EXT` or
    `VK_EXPORT_METAL_OBJECT_TYPE_METAL_COMMAND_QUEUE_BIT_EXT`
  * 
    If `flags` has the
    `VK_INSTANCE_CREATE_ENUMERATE_PORTABILITY_BIT_KHR` bit set, the list
    of enabled extensions in `ppEnabledExtensionNames` must contain
    ``VK_KHR_portability_enumeration``
  * 
    If the `pNext` chain of `VkInstanceCreateInfo` includes a
    [VkDirectDriverLoadingListLUNARG](VkDirectDriverLoadingListLUNARG.md) structure, the list of enabled
    extensions in `ppEnabledExtensionNames` must contain
    `VK_LUNARG_direct_driver_loading`
  * 
    If the `pNext` chain of `VkInstanceCreateInfo` includes a
    [VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md) structure, the list of enabled
    extensions in `ppEnabledExtensionNames` must contain
    `VK_EXT_layer_settings`
  * 
    If the `pNext` chain of `VkInstanceCreateInfo` includes a
    [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md) structure, the list of enabled extensions
    in `ppEnabledExtensionNames` must contain
    `VK_EXT_validation_features`
  * 
    If the `pNext` chain of `VkInstanceCreateInfo` includes a
    [VkValidationFlagsEXT](VkValidationFlagsEXT.md) structure, the list of enabled extensions in
    `ppEnabledExtensionNames` must contain
    `VK_EXT_validation_flags`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md), [VkDebugUtilsMessengerCreateInfoEXT](VkDebugUtilsMessengerCreateInfoEXT.md), [VkDirectDriverLoadingListLUNARG](VkDirectDriverLoadingListLUNARG.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md), or [VkValidationFlagsEXT](VkValidationFlagsEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique, with the exception of structures of type [VkDebugUtilsMessengerCreateInfoEXT](VkDebugUtilsMessengerCreateInfoEXT.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), or [VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md)
*  If `flags` is not `0`, `flags` must be a valid combination of `VkInstanceCreateFlagBits` values
*  If `pApplicationInfo` is not `NULL`, `pApplicationInfo` must be a valid pointer to a valid [VkApplicationInfo](VkApplicationInfo.md) structure
*  If `enabledLayerCount` is not `0`, `ppEnabledLayerNames` must be a valid pointer to an array of `enabledLayerCount` null-terminated UTF-8 strings
*  If `enabledExtensionCount` is not `0`, `ppEnabledExtensionNames` must be a valid pointer to an array of `enabledExtensionCount` null-terminated UTF-8 strings

## See Also

reflink:VK_VERSION_1_0, [VkApplicationInfo](VkApplicationInfo.md), tlink:VkInstanceCreateFlags, [VkStructureType](VkStructureType.md), [vkCreateInstance](vkCreateInstance.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkInstanceCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkDebugReportCallbackCreateInfoEXT](VkDebugReportCallbackCreateInfoEXT.md), [VkDebugUtilsMessengerCreateInfoEXT](VkDebugUtilsMessengerCreateInfoEXT.md), [VkDirectDriverLoadingListLUNARG](VkDirectDriverLoadingListLUNARG.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkLayerSettingsCreateInfoEXT](VkLayerSettingsCreateInfoEXT.md), [VkStructureType](VkStructureType.md), [VkValidationFeaturesEXT](VkValidationFeaturesEXT.md), [VkValidationFlagsEXT](VkValidationFlagsEXT.md), [vkCreateDebugReportCallbackEXT](vkCreateDebugReportCallbackEXT.md), [vkCreateDebugUtilsMessengerEXT](vkCreateDebugUtilsMessengerEXT.md), [vkCreateInstance](vkCreateInstance.md), [vkDestroyInstance](vkDestroyInstance.md).
