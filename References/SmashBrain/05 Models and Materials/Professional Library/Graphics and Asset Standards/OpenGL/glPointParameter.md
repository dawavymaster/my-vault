---
title: "glPointParameter"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml"
license: "SGI-B-2.0"
---

# glPointParameter

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointParameter.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glPointParameter — 
 specify point parameters

## C Specification

```c
void glPointParameterf(GLenum pname, GLfloat param);
```

```c
void glPointParameteri(GLenum pname, GLint param);
```

```c
void glPointParameterfv(GLenum pname, const GLfloat * params);
```

```c
void glPointParameteriv(GLenum pname, const GLint * params);
```

## Parameters

**pname**

Specifies a single-valued point parameter.
 `GL_POINT_FADE_THRESHOLD_SIZE`, and
 `GL_POINT_SPRITE_COORD_ORIGIN`
 are accepted.

**param**

For `glPointParameterf` and
 `glPointParameteri`, specifies the
 value that `pname` will be set to.

**params**

For `glPointParameterfv` and
 `glPointParameteriv`, specifies a
 pointer to an array where the value or values to be
 assigned to `pname` are stored.

## Description

The following values are accepted for `pname`:

**GL_POINT_FADE_THRESHOLD_SIZE**

`params` is a single floating-point value that specifies the threshold value
 to which point sizes are clamped if they exceed the specified value. The
 default value is 1.0.

**GL_POINT_SPRITE_COORD_ORIGIN**

`params` is a single enum specifying the point sprite texture coordinate origin, either `GL_LOWER_LEFT` or `GL_UPPER_LEFT`.
 The default value is `GL_UPPER_LEFT`.

## Errors

`GL_INVALID_VALUE` is generated if the value specified for
 `GL_POINT_FADE_THRESHOLD_SIZE` is less than zero.

`GL_INVALID_ENUM` is generated If the value specified for
 `GL_POINT_SPRITE_COORD_ORIGIN` is not `GL_LOWER_LEFT` or `GL_UPPER_LEFT`.

## Associated Gets

glGet with argument `GL_POINT_FADE_THRESHOLD_SIZE`

glGet with argument `GL_POINT_SPRITE_COORD_ORIGIN`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glPointParameterf | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glPointParameterfv | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glPointParameteri | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glPointParameteriv | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glPointSize

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI
 Free Software B License. For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md).
