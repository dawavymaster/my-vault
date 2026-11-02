---
title: "glBindTransformFeedback"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTransformFeedback.xml"
license: "OPUBL-1.0"
---

# glBindTransformFeedback

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTransformFeedback.xml). Copyright Copyright 2010-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glBindTransformFeedback — 
 bind a transform feedback object

## C Specification

```c
void glBindTransformFeedback(GLenum target, GLuint id);
```

## Parameters

**target**

Specifies the target to which to bind the transform feedback object `id`. `target`
 must be `GL_TRANSFORM_FEEDBACK`.

**id**

Specifies the name of a transform feedback object reserved by glGenTransformFeedbacks.

## Description

`glBindTransformFeedback` binds the transform feedback object with name `id` to the current
 GL state. `id` must be a name previously returned from a call to
 glGenTransformFeedbacks. If `id` has not
 previously been bound, a new transform feedback object with name `id` and initialized with the
 default transform state vector is created.

In the initial state, a default transform feedback object is bound and treated as
 a transform feedback object with a name of zero. If the name zero is subsequently bound, the default
 transform feedback object is again bound to the GL state.

While a transform feedback buffer object is bound, GL operations on the target
 to which it is bound affect the bound transform feedback object, and queries of the
 target to which a transform feedback object is bound return state from the bound
 object. When buffer objects are bound for transform feedback, they are attached to
 the currently bound transform feedback object. Buffer objects are used for trans-
 form feedback only if they are attached to the currently bound transform feedback
 object.

## Errors

`GL_INVALID_ENUM` is generated if `target` is not `GL_TRANSFORM_FEEDBACK`.

`GL_INVALID_OPERATION` is generated if the transform feedback operation is
 active on the currently bound transform feedback object, and that operation is not paused.

`GL_INVALID_OPERATION` is generated if `id` is not
 zero or the name of a transform feedback object returned from a previous call to
 glGenTransformFeedbacks, or
 if such a name has been deleted by glDeleteTransformFeedbacks.

## Associated Gets

glGet with argument `GL_TRANSFORM_FEEDBACK_BINDING`

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glBindTransformFeedback | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

glGenTransformFeedbacks,
 glDeleteTransformFeedbacks,
 glIsTransformFeedback,
 glBeginTransformFeedback,
 glPauseTransformFeedback,
 glResumeTransformFeedback,
 `glEndTransformFeedback`

## Copyright

Copyright 2010-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBeginTransformFeedback](glBeginTransformFeedback.md), [glDeleteTransformFeedbacks](glDeleteTransformFeedbacks.md), [glGenTransformFeedbacks](glGenTransformFeedbacks.md), [glGet](glGet.md).
