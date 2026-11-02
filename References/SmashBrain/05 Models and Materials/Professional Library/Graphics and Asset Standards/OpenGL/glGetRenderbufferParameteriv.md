---
title: "glGetRenderbufferParameteriv"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetRenderbufferParameteriv.xml"
license: "OPUBL-1.0"
---

# glGetRenderbufferParameteriv

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetRenderbufferParameteriv.xml). Copyright Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetRenderbufferParameteriv — 
 retrieve information about a bound renderbuffer object

## C Specification

```c
void glGetRenderbufferParameteriv(GLenum target, GLenum pname, GLint *params);
```

## Parameters

**target**

Specifies the target of the query operation. `target` must be `GL_RENDERBUFFER`.

**pname**

Specifies the parameter whose value to retrieve from the renderbuffer bound to `target`.

**params**

Specifies the address of an array to receive the value of the queried parameter.

## Description

`glGetRenderbufferParameteriv` retrieves information about a bound renderbuffer object. `target`
 specifies the target of the query operation and must be `GL_RENDERBUFFER`. `pname` specifies
 the parameter whose value to query and must be one of `GL_RENDERBUFFER_WIDTH`, `GL_RENDERBUFFER_HEIGHT`,
 `GL_RENDERBUFFER_INTERNAL_FORMAT`, `GL_RENDERBUFFER_RED_SIZE`, `GL_RENDERBUFFER_GREEN_SIZE`,
 `GL_RENDERBUFFER_BLUE_SIZE`, `GL_RENDERBUFFER_ALPHA_SIZE`, `GL_RENDERBUFFER_DEPTH_SIZE`,
 `GL_RENDERBUFFER_STENCIL_SIZE`, or `GL_RENDERBUFFER_SAMPLES`.

Upon a successful return from `glGetRenderbufferParameteriv`, if `pname` is `GL_RENDERBUFFER_WIDTH`,
 `GL_RENDERBUFFER_HEIGHT`, `GL_RENDERBUFFER_INTERNAL_FORMAT`, or `GL_RENDERBUFFER_SAMPLES`,
 then `params` will contain the width in pixels, the height in pixels, the internal format, or the number of samples, respectively,
 of the image of the renderbuffer currently bound to `target`.

If `pname` is `GL_RENDERBUFFER_RED_SIZE`, `GL_RENDERBUFFER_GREEN_SIZE`,
 `GL_RENDERBUFFER_BLUE_SIZE`, `GL_RENDERBUFFER_ALPHA_SIZE`, `GL_RENDERBUFFER_DEPTH_SIZE`,
 or `GL_RENDERBUFFER_STENCIL_SIZE`, then `params` will contain the actual resolutions (not the resolutions
 specified when the image array was defined) for the red, green, blue, alpha depth, or stencil components, respectively, of the image of the
 renderbuffer currently bound to `target`.

## Errors

`GL_INVALID_ENUM` is generated if `pname` is not one of the accepted tokens.

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glGetRenderbufferParameteriv | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenRenderbuffers,
 glFramebufferRenderbuffer,
 glBindRenderbuffer,
 glRenderbufferStorage,
 glRenderbufferStorageMultisample

## Copyright

Copyright 2010-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glFramebufferRenderbuffer](glFramebufferRenderbuffer.md), [glGenRenderbuffers](glGenRenderbuffers.md), [glRenderbufferStorage](glRenderbufferStorage.md), [glRenderbufferStorageMultisample](glRenderbufferStorageMultisample.md).
