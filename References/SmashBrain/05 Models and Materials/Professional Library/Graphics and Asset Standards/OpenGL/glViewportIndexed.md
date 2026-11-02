---
title: "glViewportIndexed"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml"
license: "OPUBL-1.0"
---

# glViewportIndexed

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glViewportIndexed.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glViewportIndexed — 
 set a specified viewport

## C Specification

```c
void glViewportIndexedf(GLuint index, GLfloat x, GLfloat y, GLfloat w, GLfloat h);
```

```c
void glViewportIndexedfv(GLuint index, const GLfloat *v);
```

## Parameters

**index**

Specify the first viewport to set.

**x**

**y**

For `glViewportIndexedf`, specifies the lower left corner of
 the viewport rectangle, in pixels. The initial value is (0,0).

**w**

**h**

For `glViewportIndexedf`, specifies the width and height
 of the viewport.
 When a GL context is first attached to a window,
 `w` and `h` are set to the dimensions of that
 window.

**v**

For `glViewportIndexedfv`, specifies the address of an array containing the viewport parameters.

## Description

`glViewportIndexedf` and `glViewportIndexedfv`
 specify the parameters for a single viewport.
 `index` specifies the index of the viewport
 to modify.
 `index` must be less than the value of `GL_MAX_VIEWPORTS`.
 For `glViewportIndexedf`, `x`, `y`,
 `w`, and `h` specify the left, bottom, width and height
 of the viewport in pixels, respectively.
 For `glViewportIndexedfv`, `v` contains the address of an array of floating
 point values specifying the
 left (
$x$
),
 bottom (
$y$
),
 width (
$w$
),
 and height (
$h$
)
 of each viewport, in that order. 
$x$

 and 
$y$
 give
 the location of the viewport's lower left corner, and

$w$

 and 
$h$

 give the width and height of the viewport, respectively.
 The viewport specifies the affine transformation of

$x$

 and

$y$

 from
 normalized device coordinates to window coordinates.
 Let

$(x_{nd},y_{nd})$

 be normalized device coordinates.
 Then the window coordinates

$(x_{w},y_{w})$

 are computed as follows:

$x_{w}=(x_{nd}+1)⁢(\frac{width}{2})+x$

$y_{w}=(y_{nd}+1)⁢(\frac{height}{2})+y$

The location of the viewport's bottom left corner, given by
 (
$x$
, 
$y$
)
 is clamped to be within the implementaiton-dependent viewport bounds range.
 The viewport bounds range [
$min$
, 
$max$
]
 can be determined by calling glGet with argument
 `GL_VIEWPORT_BOUNDS_RANGE`.
 Viewport width and height are silently clamped
 to a range that depends on the implementation.
 To query this range, call glGet with argument
 `GL_MAX_VIEWPORT_DIMS`.

The precision with which the GL interprets the floating point viewport bounds is implementation-dependent
 and may be determined by querying the impementation-defined constant `GL_VIEWPORT_SUBPIXEL_BITS`.

Calling `glViewportIndexedfv` is equivalent to calling glViewportArray
 with `first` set to `index`, `count` set to
 1 and `v` passsed directly. `glViewportIndexedf` is equivalent
 to:

```text
void glViewportIndexedf(GLuint index, GLfloat x, GLfloat y, GLfloat w, GLfloat h) {
 const float v[4] = { x, y, w, h };
 glViewportArrayv(index, 1, v);
 }
```

## Errors

`GL_INVALID_VALUE` is generated if `index` is greater than or equal to
 the value of `GL_MAX_VIEWPORTS`.

`GL_INVALID_VALUE` is generated if either `w` or `h` is negative.

## Associated Gets

glGet with argument `GL_VIEWPORT`

glGet with argument `GL_MAX_VIEWPORT_DIMS`

glGet with argument `GL_VIEWPORT_BOUNDS_RANGE`

glGet with argument `GL_VIEWPORT_SUBPIXEL_BITS`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glViewportIndexedf | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glViewportIndexedfv | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glDepthRange,
 glViewport,
 glViewportArray

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDepthRange](glDepthRange.md), [glGet](glGet.md), [glViewport](glViewport.md), [glViewportArray](glViewportArray.md).
