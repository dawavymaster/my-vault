---
title: "glBlendFuncSeparate"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml"
license: "SGI-B-2.0"
---

# glBlendFuncSeparate

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml). Copyright Copyright 1991-2006 Silicon Graphics, Inc. Copyright 2010-2018 Khronos Group. This document is licensed under the SGI Free Software B License. For details, see https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBlendFuncSeparate — 
 specify pixel arithmetic for RGB and alpha components separately

## C Specification

```c
void glBlendFuncSeparate(GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha);
```

```c
void glBlendFuncSeparatei(GLuint buf, GLenum srcRGB, GLenum dstRGB, GLenum srcAlpha, GLenum dstAlpha);
```

## Parameters

**buf**

For `glBlendFuncSeparatei`, specifies the index of the draw
 buffer for which to set the blend functions.

**srcRGB**

Specifies how the red, green, and blue blending factors are computed.
 The initial value is `GL_ONE`.

**dstRGB**

Specifies how the red, green, and blue destination blending factors are
 computed.
 The initial value is `GL_ZERO`.

**srcAlpha**

Specified how the alpha source blending factor is computed.
 The initial value is `GL_ONE`.

**dstAlpha**

Specified how the alpha destination blending factor is computed.
 The initial value is `GL_ZERO`.

## Description

Pixels can be drawn using a function that blends
 the incoming (source) RGBA values with the RGBA values
 that are already in the frame buffer (the destination values).
 Blending is initially disabled.
 Use glEnable and `glDisable` with argument `GL_BLEND`
 to enable and disable blending.

`glBlendFuncSeparate` defines the operation of blending for all draw buffers when it is enabled.
 `glBlendFuncSeparatei` defines the operation of blending for a single draw buffer
 specified by `buf` when enabled for that draw buffer.
 `srcRGB` specifies which method is used to scale the
 source RGB-color components.
 `dstRGB` specifies which method is used to scale the
 destination RGB-color components.
 Likewise, `srcAlpha` specifies which method is used to scale the source alpha
 color component, and `dstAlpha` specifies which method is used to scale the
 destination alpha component.
 The possible methods are described in the following table.
 Each method defines four scale factors,
 one each for red, green, blue, and alpha.

In the table and in subsequent equations, first source, second source and destination
 color components are referred to as

$(R_{s0},G_{s0},B_{s0},A_{s0})$
,

$(R_{s1},G_{s1},B_{s1},A_{s1})$
,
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
 All scale factors have range

$[0,1]$
.

```text
Parameter | RGB Factor | Alpha Factor
GL_ZERO | 0 
 0 
 0 | 0
GL_ONE | 1 
 1 
 1 | 1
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
 B | A 
 s0 

 k 
 A
GL_ONE_MINUS_SRC_COLOR | 1 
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
 B | 1 
 - 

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
 B | A 
 d 

 k 
 A
GL_ONE_MINUS_DST_COLOR | 1 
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
 B | 1 
 - 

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
 A | A 
 s0 

 k 
 A
GL_ONE_MINUS_SRC_ALPHA | 1 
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
 A | 1 
 - 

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
 A | A 
 d 

 k 
 A
GL_ONE_MINUS_DST_ALPHA | 1 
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
 A | 1 
 - 

 A 
 d 

 k 
 A
GL_CONSTANT_COLOR | R 
 c 

 G 
 c 

 B 
 c | A 
 c
GL_ONE_MINUS_CONSTANT_COLOR | 1 
 1 
 1 

 - 

 R 
 c 

 G 
 c 

 B 
 c | 1 
 - 
 A 
 c
GL_CONSTANT_ALPHA | A 
 c 

 A 
 c 

 A 
 c | A 
 c
GL_ONE_MINUS_CONSTANT_ALPHA | 1 
 1 
 1 

 - 

 A 
 c 

 A 
 c 

 A 
 c | 1 
 - 
 A 
 c
GL_SRC_ALPHA_SATURATE | i 
 i 
 i | 1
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
 B | A 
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
 B | 1 
 - 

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
 A | A 
 s1 

 k 
 A
GL_ONE_MINUS_SRC1_ALPHA | 1 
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
 A | 1 
 - 

 A 
 s1 

 k 
 A
```

In the table,

$i=min⁡(A_{s},1-A_{d})$

To determine the blended RGBA values of a pixel,
 the system uses the following equations:

$R_{d}=min⁡(k_{R},R_{s}⁢s_{R}+R_{d}⁢d_{R})$

$G_{d}=min⁡(k_{G},G_{s}⁢s_{G}+G_{d}⁢d_{G})$

$B_{d}=min⁡(k_{B},B_{s}⁢s_{B}+B_{d}⁢d_{B})$

$A_{d}=min⁡(k_{A},A_{s}⁢s_{A}+A_{d}⁢d_{A})$

Despite the apparent precision of the above equations, blending arithmetic
 is not exactly specified, because blending operates with imprecise integer
 color values. However, a blend factor that should be equal to 1 is
 guaranteed not to modify its multiplicand, and a blend factor equal to 0
 reduces its multiplicand to 0. For example, when `srcRGB` is
 `GL_SRC_ALPHA`, `dstRGB` is `GL_ONE_MINUS_SRC_ALPHA`, and

$A_{s}$

 is
 equal to

$k_{A}$
,
 the equations reduce to simple replacement:

$R_{d}=R_{s}$

$G_{d}=G_{s}$

$B_{d}=B_{s}$

$A_{d}=A_{s}$

## Notes

Incoming (source) alpha is correctly thought of as a material opacity,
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

`GL_INVALID_ENUM` is generated if either `srcRGB` or `dstRGB` is not an
 accepted value.

`GL_INVALID_VALUE` is generated by `glBlendFuncSeparatei` if `buf` is greater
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
glBlendFuncSeparate | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
glBlendFuncSeparatei | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glBlendColor,
 glBlendFunc,
 glBlendEquation,
 glClear,
 glDrawBuffer,
 glEnable,
 glLogicOp,
 glStencilFunc

## Copyright

Copyright 1991-2006 Silicon Graphics, Inc.
 Copyright 2010-2018 Khronos Group.
 This document is licensed under the SGI Free Software B License.
 For details, see
 https://khronos.org/registry/OpenGL-Refpages/LICENSES/LicenseRef-FreeB.txt.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBlendEquation](glBlendEquation.md), [glBlendFunc](glBlendFunc.md), [glClear](glClear.md), [glDrawBuffer](glDrawBuffer.md), [glEnable](glEnable.md), [glGet](glGet.md), [glIsEnabled](glIsEnabled.md), [glLogicOp](glLogicOp.md), [glStencilFunc](glStencilFunc.md).
