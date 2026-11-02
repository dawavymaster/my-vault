---
title: "VkSRTDataNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkSRTDataNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSRTDataNV - Structure specifying a transform in SRT decomposition

## C Specification

An acceleration structure SRT transform is defined by the structure:

```c
typedef struct VkSRTDataNV {
    float    sx;
    float    a;
    float    b;
    float    pvx;
    float    sy;
    float    c;
    float    pvy;
    float    sz;
    float    pvz;
    float    qx;
    float    qy;
    float    qz;
    float    qw;
    float    tx;
    float    ty;
    float    tz;
} VkSRTDataNV;
```

## Members

  * `sx` is the x component of the scale of the transform
  * `a` is one component of the shear for the transform
  * `b` is one component of the shear for the transform
  * `pvx` is the x component of the pivot point of the transform
  * `sy` is the y component of the scale of the transform
  * `c` is one component of the shear for the transform
  * `pvy` is the y component of the pivot point of the transform
  * `sz` is the z component of the scale of the transform
  * `pvz` is the z component of the pivot point of the transform
  * `qx` is the x component of the rotation quaternion
  * `qy` is the y component of the rotation quaternion
  * `qz` is the z component of the rotation quaternion
  * `qw` is the w component of the rotation quaternion
  * `tx` is the x component of the post-rotation translation
  * `ty` is the y component of the post-rotation translation
  * `tz` is the z component of the post-rotation translation

## Description

This transform decomposition consists of three elements.
The first is a matrix S, consisting of a scale, shear, and translation,
usually used to define the pivot point of the following rotation.
This matrix is constructed from the parameters above by:

S =
\left(
    \begin{matrix}
        sx & a  & b  & pvx \\
        0  & sy & c  & pvy \\
        0  & 0  & sz & pvz
    \end{matrix}
\right)

The rotation quaternion is defined as:

  {empty}:: $`R` = [ `qx`, `qy`, `qz`, `qw` ]$

This is a rotation around a conceptual normalized axis $[ ax, ay, az ]$
of amount `theta` such that:

  {empty}:: $[ `qx`, `qy`, `qz` ] = sin(`theta`/2)
            {times} [ `ax`, `ay`, `az` ]$

and

  {empty}:: $`qw` = cos(`theta`/2)$

Finally, the transform has a translation T constructed from the parameters
above by:

T =
\left(
    \begin{matrix}
        1 & 0 & 0 & tx \\
        0 & 1 & 0 & ty \\
        0 & 0 & 1 & tz
    \end{matrix}
\right)

The effective derived transform is then given by

  {empty}:: $`T` {times} `R` {times} `S`$

## See Also

reflink:VK_NV_ray_tracing_motion_blur, [VkAccelerationStructureSRTMotionInstanceNV](VkAccelerationStructureSRTMotionInstanceNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSRTDataNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureSRTMotionInstanceNV](VkAccelerationStructureSRTMotionInstanceNV.md).
