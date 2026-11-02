---
title: "glPatchParameteri"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPatchParameteri.xml"
license: "OPUBL-1.0"
---

# glPatchParameteri

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glPatchParameteri.xml). Copyright Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glPatchParameteri — 
 specifies the parameters for patch primitives

## C Specification

```c
void glPatchParameteri(GLenum pname, GLint value);
```

## Parameters

**pname**

Specifies the name of the parameter to set. The symbolc constants `GL_PATCH_VERTICES` is accepted.

**value**

Specifies the new value for the parameter given by `pname`.

**values**

Specifies the address of an array containing the new values for the parameter given by `pname`.

## Description

`glPatchParameteri` specifies the parameters that will be used for patch primitives. `pname`
 specifies the parameter to modify and must be `GL_PATCH_VERTICES`. `value` specifies
 the new value for the parameter specified by `pname`.

When `pname` is `GL_PATCH_VERTICES`, `value` specifies the number
 of vertices that will be used to make up a single patch primitive. Patch primitives are consumed by the tessellation control
 shader (if present) and subsequently used for tessellation. When primitives are specified using
 glDrawArrays or a similar function, each patch will be made
 from `parameter` control points, each represented by a vertex taken from the enabeld vertex arrays.
 `parameter` must be greater than zero, and less than or equal to the value of `GL_MAX_PATCH_VERTICES`.

## Errors

`GL_INVALID_ENUM` is generated if `pname` is not an accepted value.

`GL_INVALID_VALUE` is generated if `pname` is `GL_PATCH_VERTICES`
 and `value` is less than or equal to zero, or greater than the value of `GL_MAX_PATCH_VERTICES`.

## Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glPatchParameteri | - | - | - | ✔
```

## See Also

glDrawArrays,
 glDrawArraysInstanced,
 glDrawElements,
 glDrawRangeElements,

## Copyright

Copyright 2010-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glDrawArrays](glDrawArrays.md), [glDrawArraysInstanced](glDrawArraysInstanced.md), [glDrawElements](glDrawElements.md), [glDrawRangeElements](glDrawRangeElements.md).
