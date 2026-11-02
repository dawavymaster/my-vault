---
title: "VkClusterAccelerationStructureInstantiateClusterInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkClusterAccelerationStructureInstantiateClusterInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkClusterAccelerationStructureInstantiateClusterInfoNV - Parameters describing instantiate operation for a template cluster acceleration structure

## C Specification

The `VkClusterAccelerationStructureInstantiateClusterInfoNV` structure
is defined as:

```c
typedef struct VkClusterAccelerationStructureInstantiateClusterInfoNV {
    uint32_t                    clusterIdOffset;
    uint32_t                    geometryIndexOffset:24;
    uint32_t                    reserved:8;
    VkDeviceAddress             clusterTemplateAddress;
    VkStridedDeviceAddressNV    vertexBuffer;
} VkClusterAccelerationStructureInstantiateClusterInfoNV;
```

## Members

  * `clusterIdOffset` is an unsigned offset applied to the
    `clusterID` value stored in the cluster template.
  * `geometryIndexOffset` is a signed offset applied to the geometry
    index of each triangle.
  * `reserved` is reserved for future use.
  * `clusterTemplateAddress` is the address of a previously built
    cluster template.
  * `vertexBuffer` is a `VkStridedDeviceAddressNV` structure
    containing the vertex data for the indexed triangles stored in the
    cluster template.
    If the address in `VkStridedDeviceAddressNV` is `0` the vertex data
    is sourced from the cluster template.

## Description

### Valid Usage
  * 
    `vertexBuffer` must not be `0` if the template was built without
    vertex data
  * 
    The format in `vertexBuffer` must match the original format
    specified in [VkClusterAccelerationStructureTriangleClusterInputNV](VkClusterAccelerationStructureTriangleClusterInputNV.md)
  * 
    `reserved` must be `0`
  * 
    The maximum geometry index after using the value in
    `geometryIndexOffset` must be less than
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`maxClusterGeometryIndex`

### Valid Usage (Implicit)
*  `clusterTemplateAddress` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_NV_cluster_acceleration_structure, `VkDeviceAddress`, `VkStridedDeviceAddressNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkClusterAccelerationStructureInstantiateClusterInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkClusterAccelerationStructureTriangleClusterInputNV](VkClusterAccelerationStructureTriangleClusterInputNV.md), [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md).
