---
title: "gl_PointCoord"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_PointCoord.xml"
license: "OPUBL-1.0"
---

# gl_PointCoord

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/gl_PointCoord.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

gl_PointCoord — 
 contains the coordinate of a fragment within a point

## Declaration

 in
 `vec2`
 gl_PointCoord

## Description

gl_PointCoord is a fragment language input variable that contains
 the two-dimensional coordinates indicating where within a point primitive the current
 fragment is located. If the current primitive is not a point, then values read
 from gl_PointCoord are undefined.

gl_PointCoord.s ranges from 0.0 to 1.0 across the point horizontally
 from left to right. If `GL_POINT_SPRITE_COORD_ORIGIN` is
 `GL_LOWER_LEFT`, gl_PointCoord.t varies
 from 0.0 to 1.0 vertically from bottom to top. Otherwise, if `GL_POINT_SPRITE_COORD_ORIGIN`
 is `GL_UPPER_LEFT` then gl_PointCoord.t varies
 from 0.0 to 1.0 vertically from top to bottom. The default value of `GL_POINT_SPRITE_COORD_ORIGIN`
 is `GL_UPPER_LEFT`.

## Version Support

```text
 | OpenGL Shading Language Version
Variable Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
gl_PointCoord | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

gl_FragCoord,
 gl_FragDepth

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [gl_FragCoord](gl_FragCoord.md), [gl_FragDepth](gl_FragDepth.md).
