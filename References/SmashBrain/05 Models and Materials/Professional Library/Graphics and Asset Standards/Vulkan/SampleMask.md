---
title: "SampleMask"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# SampleMask

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
SampleMask - Coverage mask for a fragment shader invocation

## Description

`SampleMask`::

Decorating a variable with the `SampleMask` built-in decoration will make
that variable contain the [sample mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-shader-samplemask) for the
current fragment shader invocation.
A variable in the `Input` storage class decorated with `SampleMask`
will contain a bitmask of the set of samples covered by the primitive
generating the fragment during rasterization.
It has a sample bit set if and only if the sample is considered covered for
this fragment shader invocation.
`SampleMask`[] is an array of integers.
Bits are mapped to samples in a manner where bit B of mask M
(`SampleMask[M]`) corresponds to sample $32 {times} M {plus} B$.
A variable in the `Output` storage class decorated with `SampleMask`
is an array of integers forming a bit array in a manner similar to an input
variable decorated with `SampleMask`, but where each bit represents
coverage as computed by the shader.
This computed `SampleMask` is combined with the generated coverage mask
in the [multisample coverage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-covg) operation.
Variables decorated with `SampleMask` must be either an unsized array,
or explicitly sized to be no larger than the implementation-dependent
maximum sample-mask (as an array of 32-bit elements), determined by the
maximum number of samples.
If a fragment shader entry point's interface does not include an output
variable decorated with `SampleMask`, the sample mask has no effect on
the processing of a fragment.

### Valid Usage
  * 
    The `SampleMask` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `SampleMask` must be declared using the
    `Input` or `Output` {StorageClass}
  * 
    The variable decorated with `SampleMask` must be declared as an
    array of 32-bit integer values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#SampleMask).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
