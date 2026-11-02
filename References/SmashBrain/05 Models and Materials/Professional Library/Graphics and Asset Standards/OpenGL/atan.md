---
title: "atan"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/atan.xml"
license: "OPUBL-1.0"
---

# atan

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/atan.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

atan — 
 return the arc-tangent of the parameters

## Declaration

```c
genType atan(genType y, genType x);
```

```c
genType atan(genType y_over_x);
```

## Parameters

**y**

Specify the numerator of the fraction whose arctangent to return.

**x**

Specify the denominator of the fraction whose arctangent to return.

**y_over_x**

Specify the fraction whose arctangent to return.

## Description

`atan` returns either the angle whose
 trigonometric arctangent is $y \over x$ or
 `y_over_x`, depending on which overload is
 invoked. In the first overload, the signs of $y$ and $x$ are
 used to determine the quadrant that the angle lies in. The value
 returned by `atan` in this case is in the
 range $[-\pi,\pi]$. The result is undefined if $x = 0$.

For the second overload, `atan` returns the
 angle whose tangent is `y_over_x`. The
 value returned in this case is in the range
 $[-{\pi \over 2 },{\pi \over 2}]$.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
atan | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

sin,
 cos,
 tan

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
