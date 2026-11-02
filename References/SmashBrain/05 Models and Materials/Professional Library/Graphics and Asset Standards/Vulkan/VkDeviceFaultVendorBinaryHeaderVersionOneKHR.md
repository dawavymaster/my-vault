---
title: "VkDeviceFaultVendorBinaryHeaderVersionOneKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc"
license: "CC-BY-4.0"
---

# VkDeviceFaultVendorBinaryHeaderVersionOneKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/debugging.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceFaultVendorBinaryHeaderVersionOneKHR - Structure describing the layout of the vendor binary crash dump header

## C Specification

Version one of the crash dump header is defined as:

```c
typedef struct VkDeviceFaultVendorBinaryHeaderVersionOneKHR {
    uint32_t                                     headerSize;
    VkDeviceFaultVendorBinaryHeaderVersionKHR    headerVersion;
    uint32_t                                     vendorID;
    uint32_t                                     deviceID;
    uint32_t                                     driverVersion;
    uint8_t                                      pipelineCacheUUID[VK_UUID_SIZE];
    uint32_t                                     applicationNameOffset;
    uint32_t                                     applicationVersion;
    uint32_t                                     engineNameOffset;
    uint32_t                                     engineVersion;
    uint32_t                                     apiVersion;
} VkDeviceFaultVendorBinaryHeaderVersionOneKHR;
```

```c
typedef VkDeviceFaultVendorBinaryHeaderVersionOneKHR VkDeviceFaultVendorBinaryHeaderVersionOneEXT;

```

## Members

  * `headerSize` is the length in bytes of the crash dump header.
  * `headerVersion` is a `VkDeviceFaultVendorBinaryHeaderVersionKHR`
    enum value specifying the version of the header.
    A consumer of the crash dump should use the header version to interpret
    the remainder of the header.
    `headerVersion` must be written as exactly 4 bytes.
  * `vendorID` is the [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`vendorID`
    of the implementation.
  * `deviceID` is the [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`deviceID`
    of the implementation.
  * `driverVersion` is the
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`driverVersion` of the
    implementation.
  * `pipelineCacheUUID` is an array of `VK_UUID_SIZE` `uint8_t`
    values matching the
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`pipelineCacheUUID` property of
    the implementation.
  * `applicationNameOffset` is zero, or an offset from the base address
    of the crash dump header to a null-terminated UTF-8 string containing
    the name of the application.
    If `applicationNameOffset` is non-zero, this string must match the
    application name specified via
    [VkApplicationInfo](VkApplicationInfo.md)::`pApplicationName` during instance
    creation.
  * `applicationVersion` must be zero or the value specified by
    [VkApplicationInfo](VkApplicationInfo.md)::`applicationVersion` during instance
    creation.
  * `engineNameOffset` is zero, or an offset from the base address of
    the crash dump header to a null-terminated UTF-8 string containing the
    name of the engine (if any) used to create the application.
    If `engineNameOffset` is non-zero, this string must match the
    engine name specified via [VkApplicationInfo](VkApplicationInfo.md)::`pEngineName`
    during instance creation.
  * `engineVersion` must be zero or the value specified by
    [VkApplicationInfo](VkApplicationInfo.md)::`engineVersion` during instance creation.
  * `apiVersion` must be zero or the value specified by
    [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` during instance creation.

## Description

Unlike most structures declared by the Vulkan API, all fields of this
structure are written with the least significant byte first, regardless of
host byte-order.

The C language specification does not define the packing of structure
members.
This layout assumes tight structure member packing, with members laid out in
the order listed in the structure, and the intended size of the structure is
56 bytes.
If a compiler produces code that diverges from that pattern, applications
must employ another method to set values at the correct offsets.

### Valid Usage
  * 
    `headerSize` must be 56
  * 
    `headerVersion` must be
    `VK_DEVICE_FAULT_VENDOR_BINARY_HEADER_VERSION_ONE_KHR`

### Valid Usage (Implicit)
*  `headerVersion` must be a valid `VkDeviceFaultVendorBinaryHeaderVersionKHR` value

## See Also

reflink:VK_EXT_device_fault, reflink:VK_KHR_device_fault, `VkDeviceFaultVendorBinaryHeaderVersionKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceFaultVendorBinaryHeaderVersionOneKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md).
