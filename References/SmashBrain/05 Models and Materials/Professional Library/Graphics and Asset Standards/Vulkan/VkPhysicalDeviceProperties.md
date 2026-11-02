---
title: "VkPhysicalDeviceProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceProperties - Structure specifying physical device properties

## C Specification

The `VkPhysicalDeviceProperties` structure is defined as:

```c
typedef struct VkPhysicalDeviceProperties {
    uint32_t                            apiVersion;
    uint32_t                            driverVersion;
    uint32_t                            vendorID;
    uint32_t                            deviceID;
    VkPhysicalDeviceType                deviceType;
    char                                deviceName[VK_MAX_PHYSICAL_DEVICE_NAME_SIZE];
    uint8_t                             pipelineCacheUUID[VK_UUID_SIZE];
    VkPhysicalDeviceLimits              limits;
    VkPhysicalDeviceSparseProperties    sparseProperties;
} VkPhysicalDeviceProperties;
```

## Members

  * `apiVersion` is the version of Vulkan supported by the device,
    encoded as described in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-coreversions-versionnumbers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#extendingvulkan-coreversions-versionnumbers).
  * `driverVersion` is the vendor-specified version of the driver.
  * `vendorID` is a unique identifier for the _vendor_ (see below) of
    the physical device.
  * `deviceID` is a unique identifier for the physical device among
    devices available from the vendor.
  * `deviceType` is a [VkPhysicalDeviceType](VkPhysicalDeviceType.md) specifying the type of
    device.
  * `deviceName` is an array of `VK_MAX_PHYSICAL_DEVICE_NAME_SIZE`
    `char` containing a null-terminated UTF-8 string which is the name of
    the device.
  * `pipelineCacheUUID` is an array of `VK_UUID_SIZE` `uint8_t`
    values representing a universally unique identifier for the device.
  * `limits` is the [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md) structure specifying
    device-specific limits of the physical device.
    See [Limits](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits) for details.
  * `sparseProperties` is the [VkPhysicalDeviceSparseProperties](VkPhysicalDeviceSparseProperties.md)
    structure specifying various sparse related properties of the physical
    device.
    See [Sparse Properties](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-physicalprops) for details.

## Description

**NOTE**
The value of `apiVersion` may be different than the version returned by
`vkEnumerateInstanceVersion`; either higher or lower.
In such cases, the application must not use functionality that exceeds the
version of Vulkan associated with a given object.
The `pApiVersion` parameter returned by `vkEnumerateInstanceVersion`
is the version associated with a `VkInstance` and its children, except
for a [VkPhysicalDevice](VkPhysicalDevice.md) and its children.
`VkPhysicalDeviceProperties`::`apiVersion` is the version associated
with a [VkPhysicalDevice](VkPhysicalDevice.md) and its children.

**NOTE**
The encoding of `driverVersion` is implementation-defined.
It may not use the same encoding as `apiVersion`.
Applications should follow information from the _vendor_ on how to extract
the version information from `driverVersion`.

On implementations that claim support for the [Roadmap 2022](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#roadmap-2022)
profile, the major and minor version expressed by `apiVersion` must be
at least Vulkan 1.3.

The `vendorID` and `deviceID` fields are provided to allow
applications to adapt to device characteristics that are not adequately
exposed by other Vulkan queries.

**NOTE**
These may include performance profiles, hardware errata, or other
characteristics.

The _vendor_ identified by `vendorID` is the entity responsible for the
most salient characteristics of the underlying implementation of the
[VkPhysicalDevice](VkPhysicalDevice.md) being queried.

**NOTE**
For example, in the case of a discrete GPU implementation, this should be
the GPU chipset vendor.
In the case of a hardware accelerator integrated into a system-on-chip
(SoC), this should be the supplier of the silicon IP used to create the
accelerator.

If the vendor has a https://pcisig.com/membership/member-companies[PCI
vendor ID], the low 16 bits of `vendorID` must contain that PCI vendor
ID, and the remaining bits must be zero.
Otherwise, the value returned must be a valid Khronos vendor ID, obtained
as described in the [Vulkan Documentation and Extensions:
Procedures and Conventions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vulkan-styleguide) document in the section "`Registering a Vendor
ID with Khronos`".
Khronos vendor IDs are allocated starting at 0x10000, to distinguish them
from the PCI vendor ID namespace.
Khronos vendor IDs are symbolically defined in the `VkVendorId` type.

The vendor is also responsible for the value returned in `deviceID`.
If the implementation is driven primarily by a https://pcisig.com/[PCI
device] with a https://pcisig.com/[PCI device ID], the low 16 bits of
`deviceID` must contain that PCI device ID, and the remaining bits
must be zero.
Otherwise, the choice of what values to return may be dictated by operating
system or platform policies - but should uniquely identify both the device
version and any major configuration options (for example, core count in the
case of multicore devices).

**NOTE**
The same device ID should be used for all physical implementations of that
device version and configuration.
For example, all uses of a specific silicon IP GPU version and configuration
should use the same device ID, even if those uses occur in different SoCs.

## See Also

reflink:VK_VERSION_1_0, [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPhysicalDeviceSparseProperties](VkPhysicalDeviceSparseProperties.md), [VkPhysicalDeviceType](VkPhysicalDeviceType.md), `vkGetPhysicalDeviceProperties`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPhysicalDeviceSparseProperties](VkPhysicalDeviceSparseProperties.md), [VkPhysicalDeviceType](VkPhysicalDeviceType.md).
