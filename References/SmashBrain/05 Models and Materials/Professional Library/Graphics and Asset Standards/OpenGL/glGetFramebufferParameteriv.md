---
title: "glGetFramebufferParameteriv"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetFramebufferParameteriv.xml"
license: "OPUBL-1.0"
---

# glGetFramebufferParameteriv

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGetFramebufferParameteriv.xml). Copyright Copyright 2012-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetFramebufferParameteriv — 
 retrieve a named parameter from a framebuffer

## C Specification

```c
void glGetFramebufferParameteriv(GLenum target, GLenum pname, GLint * params);
```

## Parameters

**target**

The target of the operation, which must be `GL_READ_FRAMEBUFFER`,
 `GL_DRAW_FRAMEBUFFER` or `GL_FRAMEBUFFER`.

**pname**

A token indicating the parameter to be retrieved.

**params**

The address of a variable to receive the value of the parameter named `pname`.

## Description

`glGetFramebufferParameteriv` retrieves the current value of the parameter
 named `pname` from the framebuffer bound to `target`.
 `target` must be `GL_READ_FRAMEBFUFFER`,
 `GL_DRAW_FRAMEBUFFER` or `GL_FRAMEBUFFER`. The
 token `GL_FRAMEBUFFER` is treated as `GL_DRAW_FRAMEBUFFER`.
 A non-default framebuffer must be bound to `target`.

`pname` specifies the parameter to be retrieved. The values retrieved from
 the framebuffer are written into the variable whose address is given by `params`.
 The following symbols are accepted in `pname`:

**GL_FRAMEBUFFER_DEFAULT_WIDTH**

The value of `GL_FRAMEBUFFER_DEFAULT_WIDTH` for the framebuffer is written to the
 single integer variable whose address is given by `params`.

**GL_FRAMEBUFFER_DEFAULT_HEIGHT**

The value of `GL_FRAMEBUFFER_DEFAULT_HEIGHT` for the framebuffer is written to the
 single integer variable whose address is given by `params`.

**GL_FRAMEBUFFER_DEFAULT_SAMPLES**

The value of `GL_FRAMEBUFFER_DEFAULT_SAMPLES` for the framebuffer is written to the
 single integer variable whose address is given by `params`.

**GL_FRAMEBUFFER_DEFAULT_FIXED_SAMPLE_LOCATIONS**

If the value of `GL_FRAMEBUFFER_DEFAULT_FIXED_SAMPLE_LOCATIONS` for the framebuffer is `GL_TRUE`
 then the single integer variable whose address is in `params` is set to one,
 otherwise it is set to zero.

**GL_FRAMEBUFFER_DEFAULT_LAYERS**

`params` returns the value of `GL_FRAMEBUFFER_DEFAULT_LAYERS` for the framebuffer.

## Errors

`GL_INVALID_ENUM` is generated if `target` is not one of the accepted
 framebuffer targets.

`GL_INVALID_ENUM` is generated if `pname` is not one of the accepted
 parameter names.

`GL_INVALID_OPERATION` is generated if the default framebuffer is bound to `target`.

`params` should be the address of a variable to which the client has write access otherwise
 undefined behavior, including process termination may occur.

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glGetFramebufferParameteriv | - | - | ✔ | ✔
```

## See Also

glFramebufferParameteri.

## Copyright

Copyright 2012-2015 Khronos Group. 
 This material may be distributed subject to the terms and conditions set forth in 
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glFramebufferParameteri](glFramebufferParameteri.md).
