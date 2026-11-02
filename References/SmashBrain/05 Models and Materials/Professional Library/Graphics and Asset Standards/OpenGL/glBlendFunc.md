---
title: "glBlendFunc"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml"
license: "SGI-B-2.0"
---

# glBlendFunc

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2014 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBlendFunc — 
 specify pixel arithmetic

## C Specification

```c
void glBlendFunc(GLenum sfactor, GLenum dfactor);
```

```c
void glBlendFunci(GLuint buf, GLenum sfactor, GLenum dfactor);
```

## Parameters

**buf**

For `glBlendFunci`, specifies the index of the draw
 buffer for which to set the blend function.

**sfactor**

Specifies how the red, green, blue,
 and alpha source blending factors are computed.
 The initial value is `GL_ONE`.

**dfactor**

Specifies how the red, green, blue,
 and alpha destination blending factors are computed.
 The following symbolic constants are accepted:
 `GL_ZERO`,
 `GL_ONE`,
 `GL_SRC_COLOR`,
 `GL_ONE_MINUS_SRC_COLOR`,
 `GL_DST_COLOR`,
 `GL_ONE_MINUS_DST_COLOR`,
 `GL_SRC_ALPHA`,
 `GL_ONE_MINUS_SRC_ALPHA`,
 `GL_DST_ALPHA`,
 `GL_ONE_MINUS_DST_ALPHA`.
 `GL_CONSTANT_COLOR`,
 `GL_ONE_MINUS_CONSTANT_COLOR`,
 `GL_CONSTANT_ALPHA`, and
 `GL_ONE_MINUS_CONSTANT_ALPHA`.
 The initial value is `GL_ZERO`.

## Description

Pixels can be drawn using a function that blends
 the incoming (source) RGBA values with the RGBA values
 that are already in the frame buffer (the destination values).
 Blending is initially disabled.
 Use glEnable and `glDisable` with argument `GL_BLEND`
 to enable and disable blending.

`glBlendFunc` defines the operation of blending for all draw buffers when it is enabled.
 `glBlendFunci` defines the operation of blending for a single draw buffer
 specified by `buf` when enabled for that draw buffer.
 `sfactor` specifies which method is used to scale the
 source color components.
 `dfactor` specifies which method is used to scale the
 destination color components.
 Both parameters must be one of the following symbolic constants:
 `GL_ZERO`,
 `GL_ONE`,
 `GL_SRC_COLOR`,
 `GL_ONE_MINUS_SRC_COLOR`,
 `GL_DST_COLOR`,
 `GL_ONE_MINUS_DST_COLOR`,
 `GL_SRC_ALPHA`,
 `GL_ONE_MINUS_SRC_ALPHA`,
 `GL_DST_ALPHA`,
 `GL_ONE_MINUS_DST_ALPHA`,
 `GL_CONSTANT_COLOR`,
 `GL_ONE_MINUS_CONSTANT_COLOR`,
 `GL_CONSTANT_ALPHA`,
 `GL_ONE_MINUS_CONSTANT_ALPHA`,
 `GL_SRC_ALPHA_SATURATE`,
 `GL_SRC1_COLOR`,
 `GL_ONE_MINUS_SRC1_COLOR`,
 `GL_SRC1_ALPHA`, and
 `GL_ONE_MINUS_SRC1_ALPHA`.
 The possible methods are described in the following table.
 Each method defines four scale factors,
 one each for red, green, blue, and alpha.
 In the table and in subsequent equations, first source, second source
 and destination color components are referred to as

$(R_{s0},G_{s0},B_{s0},A_{s0})$
,

$(R_{s1},G_{s1},B_{s1},A_{s1})$

 and

$(R_{d},G_{d},B_{d},A_{d})$
, respectively.
 The color specified by glBlendColor is referred to as

$(R_{c},G_{c},B_{c},A_{c})$
.
 They are understood to have integer values between 0 and

$(k_{R},k_{G},k_{B},k_{A})$
,
 where

$k_{c}=2^{m_{c}}-1$

and

$(m_{R},m_{G},m_{B},m_{A})$

 is the number of red,
 green,
 blue,
 and alpha bitplanes.

Source and destination scale factors are referred to as

$(s_{R},s_{G},s_{B},s_{A})$

 and

$(d_{R},d_{G},d_{B},d_{A})$
.
 The scale factors described in the table,
 denoted

$(f_{R},f_{G},f_{B},f_{A})$
,
 represent either source or destination factors.
 All scale factors have range

$[0,1]$
.

```text
Parameter | f 
 R 

 f 
 G 

 f 
 B 

 f 
 A
GL_ZERO | 0 
 0 
 0 
 0
GL_ONE | 1 
 1 
 1 
 1
GL_SRC_COLOR | R 
 s0 

 k 
 R 

 G 
 s0 

 k 
 G 

 B 
 s0 

 k 
 B 

 A 
 s0 

 k 
 A
GL_ONE_MINUS_SRC_COLOR | 1 
 1 
 1 
 1 

 - 

 R 
 s0 

 k 
 R 

 G 
 s0 

 k 
 G 

 B 
 s0 

 k 
 B 

 A 
 s0 

 k 
 A
GL_DST_COLOR | R 
 d 

 k 
 R 

 G 
 d 

 k 
 G 

 B 
 d 

 k 
 B 

 A 
 d 

 k 
 A
GL_ONE_MINUS_DST_COLOR | 1 
 1 
 1 
 1 

 - 

 R 
 d 

 k 
 R 

 G 
 d 

 k 
 G 

 B 
 d 

 k 
 B 

 A 
 d 

 k 
 A
GL_SRC_ALPHA | A 
 s0 

 k 
 A 

 A 
 s0 

 k 
 A 

 A 
 s0 

 k 
 A 

 A 
 s0 

 k 
 A
GL_ONE_MINUS_SRC_ALPHA | 1 
 1 
 1 
 1 

 - 

 A 
 s0 

 k 
 A 

 A 
 s0 

 k 
 A 

 A 
 s0 

 k 
 A 

 A 
 s0 

 k 
 A
GL_DST_ALPHA | A 
 d 

 k 
 A 

 A 
 d 

 k 
 A 

 A 
 d 

 k 
 A 

 A 
 d 

 k 
 A
GL_ONE_MINUS_DST_ALPHA | 1 
 1 
 1 
 1 

 - 

 A 
 d 

 k 
 A 

 A 
 d 

 k 
 A 

 A 
 d 

 k 
 A 

 A 
 d 

 k 
 A
GL_CONSTANT_COLOR | R 
 c 

 G 
 c 

 B 
 c 

 A 
 c
GL_ONE_MINUS_CONSTANT_COLOR | 1 
 1 
 1 
 1 

 - 

 R 
 c 

 G 
 c 

 B 
 c 

 A 
 c
GL_CONSTANT_ALPHA | A 
 c 

 A 
 c 

 A 
 c 

 A 
 c
GL_ONE_MINUS_CONSTANT_ALPHA | 1 
 1 
 1 
 1 

 - 

 A 
 c 

 A 
 c 

 A 
 c 

 A 
 c
GL_SRC_ALPHA_SATURATE | i 
 i 
 i 
 1
GL_SRC1_COLOR | R 
 s1 

 k 
 R 

 G 
 s1 

 k 
 G 

 B 
 s1 

 k 
 B 

 A 
 s1 

 k 
 A
GL_ONE_MINUS_SRC1_COLOR | 1 
 1 
 1 
 1 

 - 

 R 
 s1 

 k 
 R 

 G 
 s1 

 k 
 G 

 B 
 s1 

 k 
 B 

 A 
 s1 

 k 
 A
GL_SRC1_ALPHA | A 
 s1 

 k 
 A 

 A 
 s1 

 k 
 A 

 A 
 s1 

 k 
 A 

 A 
 s1 

 k 
 A
GL_ONE_MINUS_SRC1_ALPHA | 1 
 1 
 1 
 1 

 - 

 A 
 s1 

 k 
 A 

 A 
 s1 

 k 
 A 

 A 
 s1 

 k 
 A 

 A 
 s1 

 k 
 A
```

In the table,

$i=\frac{min⁡(A_{s},k_{A}-A_{d})}{k_{A}}$

To determine the blended RGBA values of a pixel,
 the system uses the following equations:

$R_{d}=min⁡(k_{R},R_{s}⁢s_{R}+R_{d}⁢d_{R})$

$G_{d}=min⁡(k_{G},G_{s}⁢s_{G}+G_{d}⁢d_{G})$

$B_{d}=min⁡(k_{B},B_{s}⁢s_{B}+B_{d}⁢d_{B})$

$A_{d}=min⁡(k_{A},A_{s}⁢s_{A}+A_{d}⁢d_{A})$

Despite the apparent precision of the above equations,
 blending arithmetic is not exactly specified,
 because blending operates with imprecise integer color values.

## Examples

Transparency is best implemented using blend function
 (`GL_SRC_ALPHA`, `GL_ONE_MINUS_SRC_ALPHA`)
 with primitives sorted from farthest to nearest.
 Note that this transparency calculation does not require
 the presence of alpha bitplanes in the frame buffer.

Blend function
 (`GL_SRC_ALPHA`, `GL_ONE_MINUS_SRC_ALPHA`)
 is also useful for rendering antialiased points and lines
 in arbitrary order.

Polygon antialiasing is optimized using blend function
 (`GL_SRC_ALPHA_SATURATE`, `GL_ONE`)
 with polygons sorted from nearest to farthest.
 (See the glEnable, `glDisable` reference page and the
 `GL_POLYGON_SMOOTH` argument for information on polygon antialiasing.)
 Destination alpha bitplanes,
 which must be present for this blend function to operate correctly,
 store the accumulated coverage.

## Notes

Incoming (source) alpha would typically be used as a material opacity,
 ranging from 1.0
 (
$K_{A}$
),
 representing complete opacity,
 to 0.0 (0), representing complete
 transparency.

When more than one color buffer is enabled for drawing,
 the GL performs blending separately for each enabled buffer,
 using the contents of that buffer for destination color.
 (See glDrawBuffer.)

When dual source blending is enabled (i.e., one of the blend factors requiring
 the second color input is used), the maximum number of enabled draw buffers
 is given by `GL_MAX_DUAL_SOURCE_DRAW_BUFFERS`, which may
 be lower than `GL_MAX_DRAW_BUFFERS`.

## Errors

`GL_INVALID_ENUM` is generated if either `sfactor`
 or `dfactor` is not an accepted value.

`GL_INVALID_VALUE` is generated by `glBlendFunci` if `buf` is greater
 than or equal to the value of `GL_MAX_DRAW_BUFFERS`.

## Associated Gets

glGet with argument `GL_BLEND_SRC_RGB`

glGet with argument `GL_BLEND_SRC_ALPHA`

glGet with argument `GL_BLEND_DST_RGB`

glGet with argument `GL_BLEND_DST_ALPHA`

glIsEnabled with argument `GL_BLEND`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glBlendFunc | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glBlendFunci | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glBlendColor,
 glBlendEquation,
 glBlendFuncSeparate,
 glClear,
 glDrawBuffer,
 glEnable,
 glLogicOp,
 glStencilFunc

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2014 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBlendEquation](glBlendEquation.md), [glBlendFuncSeparate](glBlendFuncSeparate.md), [glClear](glClear.md), [glDrawBuffer](glDrawBuffer.md), [glEnable](glEnable.md), [glGet](glGet.md), [glIsEnabled](glIsEnabled.md), [glLogicOp](glLogicOp.md), [glStencilFunc](glStencilFunc.md).
