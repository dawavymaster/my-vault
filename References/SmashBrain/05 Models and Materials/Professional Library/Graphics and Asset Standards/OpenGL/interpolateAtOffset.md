---
title: "interpolateAtOffset"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/interpolateAtOffset.xml"
license: "OPUBL-1.0"
---

# interpolateAtOffset

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/interpolateAtOffset.xml). Copyright Copyright 2011-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

interpolateAtOffset — 
 sample a varying at specified offset from the center of a pixel

## Declaration

```c
float interpolateAtOffset(float interpolant, vec2 offset);
```

```c
vec2 interpolateAtOffset(vec2 interpolant, vec2 offset);
```

```c
vec3 interpolateAtOffset(vec3 interpolant, vec2 offset);
```

```c
vec4 interpolateAtOffset(vec4 interpolant, vec2 offset);
```

## Parameters

**interpolant**

Specifies the interpolant to be sampled at the specified offset.

**offset**

Specifies the offset from the center of the pixel at which to sample `interpolant`.

## Description

`interpolateAtOffset` returns the value of the input varying `interpolant`
 sampled at an offset from the center of the pixel specified by `offset`. The two floating-point
 components of `offset` give the offset in pixels in the x and y
 directions from the center of the pixel, respectively. An offset of (0, 0) identifies the center of the pixel. The range and granularity of
 offsets supported by this function is implementation-dependent, and can be queried with 
 `GL_MIN_FRAGMENT_INTERPOLATION_OFFSET`, `GL_MAX_FRAGMENT_INTERPOLATION_OFFSET`
 and `GL_FRAGMENT_INTERPOLATION_OFFSET_BITS`.

## Version Support

```text
 | OpenGL ES Shading Language Version
Function Name | 1.00 | 3.00 | 3.10 | 3.20
interpolateAtoOffset | - | - | - | ✔
```

## See Also

interpolateAtCentroid,
 interpolateAtSample

## Copyright

Copyright 2011-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
