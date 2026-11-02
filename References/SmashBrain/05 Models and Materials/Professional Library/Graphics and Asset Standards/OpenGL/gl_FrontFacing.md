---
title: "gl_FrontFacing"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_FrontFacing.xml"
license: "OPUBL-1.0"
---

# gl_FrontFacing

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_FrontFacing.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

gl_FrontFacing — 
 indicates whether a primitive is front or back facing

## Declaration

 in
 `bool`
 gl_FrontFacing

## Description

Available only in the fragment language, gl_FrontFacing is an input variable
 whose value is `true` if the fragment belongs to a front-facing primitive and
 false otherwise. The determination of whether a triangle primitive is front-facing is made by
 examining the sign of the area of the triangle, including a possible reversal of this sign
 as controlled by glFrontFace. One way to compute this area is:

$a=\frac{1}{2}∑_{j=0}^{n-1}x_{w}^{i}y_{w}^{i+1}-x_{w}^{i+1}y_{w}^{i}$

where

$x_{w}^{i}$
 and

$y_{w}^{i}$
 are
 the x and y window coordinates of the ith vertex of the n-vertex polygon.

The sign of this computation is negated when the value of
 `GL_CLIP_ORIGIN` (the clip volume origin, set
 with
 glClipControl)
 is `GL_UPPER_LEFT`.

## Version Support

```text
 | OpenGL Shading Language Version
Variable Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
gl_FrontFacing | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

gl_FragCoord,
 glClipControl

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glClipControl](glClipControl.md), [gl_FragCoord](gl_FragCoord.md).
